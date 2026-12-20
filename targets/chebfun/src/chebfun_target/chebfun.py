"""1D ``Chebfun`` vertical slice on arbitrary finite intervals ``[a, b]``."""

from __future__ import annotations

import ast
import math
from collections.abc import Callable
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebtech2 import chebtech, chebtech2


class Full1DRequiredError(RuntimeError):
    """Raised by the compact ``lite`` Chebfun wrapper when full translated v5 is required."""


def _eval_string_expr(expr: str) -> Callable[[NDArray[Any]], Any]:
    """Safely compile a MATLAB-style 1D string expression like ``'x'``, ``'t'``, or ``'sin(t)'``."""
    import re

    py_expr = (
        expr.strip()
        .replace(".^", "**")
        .replace("^", "**")
        .replace(".*", "*")
        .replace("./", "/")
    )
    py_expr = re.sub(r"\b(\d+(?:\.\d*)?)i\b", r"\1j", py_expr)
    tree = ast.parse(py_expr, mode="eval")
    allowed_funcs: dict[str, Any] = {
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "exp": np.exp,
        "log": np.log,
        "sqrt": np.sqrt,
        "abs": np.abs,
        "sinh": np.sinh,
        "cosh": np.cosh,
        "tanh": np.tanh,
    }
    # Determine free independent variable name (e.g. 'x', 't', 's', etc.)
    free_names: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and n.id not in allowed_funcs and n.id not in ("pi", "i", "j"):
            free_names.add(n.id)
    if len(free_names) > 1:
        msg = f"Multiple free variables in chebfun string expression: {sorted(free_names)!r}"
        raise ValueError(msg)
    indep_var = next(iter(free_names), "x")

    def _eval_node(node: ast.AST, x_val: NDArray[Any]) -> Any:
        if isinstance(node, ast.Expression):
            return _eval_node(node.body, x_val)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float, complex)):
            return complex(node.value) if isinstance(node.value, complex) else float(node.value)
        if isinstance(node, ast.Name):
            if node.id == indep_var:
                return x_val
            if node.id == "pi":
                return math.pi
            if node.id in ("i", "j"):
                return 1j
            msg = f"Unknown symbol in chebfun string expression: {node.id!r}"
            raise ValueError(msg)
        if isinstance(node, ast.UnaryOp):
            v = _eval_node(node.operand, x_val)
            if isinstance(node.op, ast.UAdd):
                return +v
            if isinstance(node.op, ast.USub):
                return -v
        if isinstance(node, ast.BinOp):
            lhs = _eval_node(node.left, x_val)
            rhs = _eval_node(node.right, x_val)
            if isinstance(node.op, ast.Add):
                return lhs + rhs
            if isinstance(node.op, ast.Sub):
                return lhs - rhs
            if isinstance(node.op, ast.Mult):
                return lhs * rhs
            if isinstance(node.op, ast.Div):
                return lhs / rhs
            if isinstance(node.op, ast.Pow):
                return lhs**rhs
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            fn = allowed_funcs.get(node.func.id)
            if fn is None:
                msg = f"Unsupported function in chebfun string expression: {node.func.id!r}"
                raise ValueError(msg)
            return fn(*(_eval_node(a, x_val) for a in node.args))
        msg = f"Unsupported expression in chebfun string: {expr!r}"
        raise ValueError(msg)

    def _compiled(x_val: NDArray[Any]) -> Any:
        res = _eval_node(tree, x_val)
        return np.asarray(res, dtype=np.float64) if not isinstance(res, np.ndarray) else res

    return _compiled


class Chebfun(ml.MatlabObject):
    """Single-piece 1D smooth Chebfun on ``[a, b]`` backed by translated ``chebtech2`` kernels."""

    def __init__(
        self,
        op: Any = None,
        domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
        *,
        tech: chebtech | None = None,
        tol: float | None = None,
    ) -> None:
        dom_arr = np.asarray(domain, dtype=np.float64).ravel()
        if dom_arr.size != 2 or dom_arr[0] >= dom_arr[1]:
            msg = f"Expected strictly increasing 2-point domain [a, b], got {domain!r}"
            raise ValueError(msg)
        self.domain: tuple[float, float] = (float(dom_arr[0]), float(dom_arr[1]))
        self.tech: chebtech

        if tech is not None:
            self.tech = tech
            return

        if op is None:
            self.tech = chebtech2()
            return

        if isinstance(op, Chebfun):
            self.domain = op.domain
            self.tech = op.tech.copy()
            return

        a, b = self.domain
        if isinstance(op, str):
            op = _eval_string_expr(op)

        if callable(op):
            def mapped(t: NDArray[Any]) -> Any:
                x_phys = 0.5 * (b - a) * t + 0.5 * (a + b)
                res = op(x_phys)
                arr = ml.ml_array(res)
                if arr.size == 1 and t.size > 1:
                    arr = np.full(t.shape, arr.reshape(-1)[0], dtype=arr.dtype)
                if arr.size > 0 and not np.all(np.isfinite(arr)):
                    msg = (
                        f"Function evaluated to non-finite values (Inf/NaN) on [{a:g}, {b:g}]. "
                        "Single-piece smooth Chebfun does not yet support poles or singularities."
                    )
                    raise ValueError(msg)
                return arr

            pref = chebtech.techPref()
            pref.maxLength = 4097
            if tol is not None:
                pref.chebfuneps = float(tol)
            self.tech = chebtech2(mapped, ml.ml_empty(), pref)
            if not self.ishappy:
                msg = (
                    f"Chebfun did not converge within {self.length()} Chebyshev points "
                    f"on [{a:g}, {b:g}]. The function likely has a pole, discontinuity, or "
                    "extreme oscillation inside the domain (single-piece smooth Chebfun does "
                    "not yet support splitting or poles — try narrowing the domain away from "
                    "singularities)."
                )
                raise ValueError(msg)
            return

        # Constant or discrete values at Chebyshev points on [a, b]
        pref = chebtech.techPref()
        if tol is not None:
            pref.chebfuneps = float(tol)
        arr_op = ml.ml_array(op)
        if arr_op.size == 1:
            self.tech = chebtech2(ml.ml_cell((ml.ml_empty(), arr_op)), ml.ml_empty(), pref)
        else:
            self.tech = chebtech2(arr_op, ml.ml_empty(), pref)

    @property
    def coeffs(self) -> NDArray[Any]:
        return np.asarray(self.tech.coeffs)

    @property
    def ishappy(self) -> bool:
        return bool(ml.ml_bool(self.tech.ishappy))

    def length(self) -> int:
        return ml.ml_int(self.tech.length())

    def isempty(self) -> bool:
        return bool(ml.ml_bool(self.tech.isempty()))

    def vscale(self) -> NDArray[np.float64]:
        return np.asarray(self.tech.vscale(), dtype=np.float64)

    def chebcoeffs(self, n: Any = None) -> NDArray[Any]:
        if n is None:
            return np.asarray(self.tech.chebcoeffs())
        return np.asarray(self.tech.chebcoeffs(n))

    def _to_unit(self, x: Any) -> NDArray[Any]:
        a, b = self.domain
        return (2.0 * ml.ml_array(x) - (a + b)) / (b - a)

    def _from_unit(self, t: NDArray[Any]) -> NDArray[Any]:
        a, b = self.domain
        return 0.5 * (b - a) * t + 0.5 * (a + b)

    def feval(self, x: Any) -> NDArray[Any]:
        return np.asarray(self.tech.feval(self._to_unit(x)))

    def __call__(self, x: Any) -> NDArray[Any]:
        return self.feval(x)

    def compose(self, fn: Callable[[Any], Any]) -> Chebfun:
        """Construct ``Chebfun`` representing ``fn(self(x))`` on ``self.domain``."""
        return Chebfun(lambda x: fn(self(x)), self.domain)

    def _check_same_domain(self, other: Chebfun) -> None:
        if not np.allclose(self.domain, other.domain, rtol=1e-14, atol=1e-14):
            msg = f"Domain mismatch: {self.domain} vs {other.domain}"
            raise ValueError(msg)

    def __neg__(self) -> Chebfun:
        return Chebfun(domain=self.domain, tech=-self.tech)

    def __pos__(self) -> Chebfun:
        return Chebfun(domain=self.domain, tech=+self.tech)

    def __add__(self, other: Any) -> Any:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech + other.tech)
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=self.tech + other)

    def __radd__(self, other: Any) -> Any:
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=other + self.tech)

    def __sub__(self, other: Any) -> Any:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech - other.tech)
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=self.tech - other)

    def __rsub__(self, other: Any) -> Any:
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=other - self.tech)

    def __mul__(self, other: Any) -> Any:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech * other.tech)
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=self.tech * other)

    def __rmul__(self, other: Any) -> Any:
        if isinstance(other, ml.MatlabObject):
            return NotImplemented
        return Chebfun(domain=self.domain, tech=other * self.tech)

    def __truediv__(self, other: Any) -> Chebfun:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)

            def _div_cf(x: NDArray[Any]) -> Any:
                with np.errstate(divide="ignore", invalid="ignore"):
                    return self(x) / other(x)

            return Chebfun(_div_cf, self.domain)
        scalar = float(ml.ml_scalar(other))
        if scalar == 0.0:
            msg = "Division by zero in Chebfun."
            raise ZeroDivisionError(msg)
        return Chebfun(domain=self.domain, tech=self.tech * (1.0 / scalar))

    def __rtruediv__(self, other: Any) -> Chebfun:
        num = ml.ml_array(other)

        def _rdiv(x: NDArray[Any]) -> Any:
            with np.errstate(divide="ignore", invalid="ignore"):
                return num / self(x)

        return Chebfun(_rdiv, self.domain)

    def __pow__(self, exponent: Any) -> Chebfun:
        if isinstance(exponent, Chebfun):
            self._check_same_domain(exponent)
            return Chebfun(lambda x: np.power(self(x), exponent(x)), self.domain)
        p = float(ml.ml_scalar(exponent))
        return Chebfun(lambda x: np.power(self(x), p), self.domain)

    def __rpow__(self, base: Any) -> Chebfun:
        b = float(ml.ml_scalar(base))
        return Chebfun(lambda x: np.power(b, self(x)), self.domain)

    def diff(self, k: int | Any = 1) -> Chebfun:
        k_int = ml.ml_int(k)
        if k_int == 0:
            return cast(Chebfun, self.copy())
        a, b = self.domain
        scale = (2.0 / (b - a)) ** k_int
        dtech = self.tech.diff(k_int)
        dtech.coeffs = dtech.coeffs * scale
        return Chebfun(domain=self.domain, tech=dtech)

    def cumsum(self) -> Chebfun:
        a, b = self.domain
        ctech = self.tech.cumsum()
        ctech.coeffs = ctech.coeffs * (0.5 * (b - a))
        return Chebfun(domain=self.domain, tech=ctech)

    def sum(self) -> NDArray[Any]:
        a, b = self.domain
        return np.asarray(self.tech.sum() * (0.5 * (b - a)))

    def mean(self) -> NDArray[Any]:
        a, b = self.domain
        return np.asarray(self.sum() / (b - a))

    def norm(self, p: Any = 2) -> NDArray[np.float64]:
        if p == ml.inf or (isinstance(p, str) and p.lower() == "inf"):
            vals = self.tech.minandmax()
            arr = vals[0] if isinstance(vals, tuple) else vals
            return ml.ml_array(float(np.max(np.abs(arr))))
        p_val = float(ml.ml_scalar(p))
        if p_val == 2.0:
            return ml.ml_array(float(np.sqrt(ml.ml_scalar((self * self).sum()))))
        if p_val == 1.0:
            return ml.ml_array(float(ml.ml_scalar(self.compose(np.abs).sum())))
        integral = ml.ml_scalar(self.compose(lambda y: np.abs(y) ** p_val).sum())
        return ml.ml_array(float(np.power(integral, 1.0 / p_val)))

    def roots(self) -> NDArray[np.float64]:
        r_unit = np.asarray(self.tech.roots(), dtype=np.float64)
        if r_unit.size == 0:
            return r_unit
        return self._from_unit(r_unit)

    def minandmax(self) -> Any:
        req = ml.nargout()
        with ml.nargout_context(2):
            vals, pos_unit = self.tech.minandmax()
        vals_arr = np.asarray(vals)
        pos_arr = np.asarray(pos_unit)
        pos_phys = self._from_unit(pos_arr) if pos_arr.size > 0 else pos_arr
        if req <= 1:
            return vals_arr
        return (vals_arr, pos_phys)

    def min(self) -> Any:
        req = ml.nargout()
        with ml.nargout_context(2):
            vals, pos = self.minandmax()
        v = ml.ml_array(vals[0, 0])
        if req <= 1:
            return v
        return (v, ml.ml_array(pos[0, 0]))

    def max(self) -> Any:
        req = ml.nargout()
        with ml.nargout_context(2):
            vals, pos = self.minandmax()
        v = ml.ml_array(vals[1, 0])
        if req <= 1:
            return v
        return (v, ml.ml_array(pos[1, 0]))

    def _require_full1d(self, op_name: str) -> Any:
        msg = (
            f"Chebfun.{op_name}() requires piecewise splitting in the 'full1d' bundle "
            "(chebfun_full1d.zip)."
        )
        raise Full1DRequiredError(msg)

    def abs(self) -> Chebfun:
        r = self.roots()
        if r.size > 0:
            self._require_full1d("abs")
        return self.compose(np.abs)

    def sign(self) -> Any:
        return self._require_full1d("sign")

    def round(self) -> Any:
        return self._require_full1d("round")

    def floor(self) -> Any:
        return self._require_full1d("floor")

    def ceil(self) -> Any:
        return self._require_full1d("ceil")

    def fix(self) -> Any:
        return self._require_full1d("fix")

    def heaviside(self) -> Any:
        return self._require_full1d("heaviside")

    def lt(self, _other: Any) -> Any:
        return self._require_full1d("lt")

    def gt(self, _other: Any) -> Any:
        return self._require_full1d("gt")

    def le(self, _other: Any) -> Any:
        return self._require_full1d("le")

    def ge(self, _other: Any) -> Any:
        return self._require_full1d("ge")

    def eq(self, _other: Any) -> Any:
        return self._require_full1d("eq")

    def ne(self, _other: Any) -> Any:
        return self._require_full1d("ne")

    def __lt__(self, other: Any) -> Any:
        return self.lt(other)

    def __gt__(self, other: Any) -> Any:
        return self.gt(other)

    def __le__(self, other: Any) -> Any:
        return self.le(other)

    def __ge__(self, other: Any) -> Any:
        return self.ge(other)

    def __repr__(self) -> str:
        a, b = self.domain
        vs = float(ml.ml_scalar(self.vscale()))
        return f"chebfun column ([{a:g}, {b:g}], length={self.length()}, vscale={vs:.3g})"

    @staticmethod
    def dct(u: Any, kind: Any = 2) -> Any:
        from chebfun_target.translated.chebfun.dct import dct as _dct

        return _dct(u, kind)

    @staticmethod
    def idct(u: Any, kind: Any = 2) -> Any:
        from chebfun_target.translated.chebfun.idct import idct as _idct

        return _idct(u, kind)


def chebfun(
    op: Callable[[NDArray[Any]], Any] | Any = None,
    domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
    *,
    tol: float | None = None,
) -> Chebfun:
    """Construct a 1D ``Chebfun`` on *domain* (default ``[-1, 1]``)."""
    return Chebfun(op, domain, tol=tol)

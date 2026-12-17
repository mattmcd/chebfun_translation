"""Pythonic & MATLAB-compatible ``chebop`` facade backed by translated Chebfun v5 ``@chebop``.

Delegates all linear BVPs, nonlinear BVPs (damped Newton + ``@adchebfun``), periodic BVPs
(``@trigcolloc`` / ``@trigspec``), ultraspherical solves (``@ultraS``), differential
eigenvalue problems (``eigs``), operator exponentials (``expm``), coupled ODE systems,
and IVPs (``@treeVar`` + ``scipy.integrate.solve_ivp``) directly to the mechanically
translated ``chebfun_target.translated.chebop`` stack.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np

import matlab_runtime_numpy as ml
from chebfun_target.chebfun import Chebfun
from chebfun_target.chebtech2 import chebtech2_from_coeffs
from chebfun_target.translated.chebfun._class import chebfun as chebfun_v5
from chebfun_target.translated.chebop._class import chebop as chebop_v5
from chebfun_target.translated.chebtech2._class import chebtech2 as chebtech2_v5


def _to_v5_arg(val: Any) -> Any:
    """Convert Phase-5 ``Chebfun`` wrappers to translated ``chebfun_v5`` where needed."""
    if isinstance(val, Chebfun):
        coeffs = np.asarray(val.coeffs, dtype=np.float64).reshape((-1, 1))
        dom = ml.ml_array(np.asarray(val.domain, dtype=np.float64).reshape((1, -1)))
        return chebfun_v5(coeffs, dom, "coeffs")
    return val


def _maybe_wrap_phase5_chebfun(sol: Any) -> Any:
    """Wrap single-piece smooth ``chebtech2`` scalar solutions in ``Chebfun`` for compatibility.

    Piecewise, periodic (``trigtech``), singular (``singfun``/``deltafun``), array-valued,
    and ``chebmatrix`` system solutions are returned directly as translated v5 objects.
    """
    if not isinstance(sol, chebfun_v5):
        return sol
    try:
        dom = np.asarray(ml.ml_getfield(sol, "domain"), dtype=np.float64).ravel()
        if dom.size != 2 or not np.all(np.isfinite(dom)):
            return sol
        funs = ml.ml_getfield(sol, "funs")
        if not isinstance(funs, list) or len(funs) != 1 or len(funs[0]) != 1:
            return sol
        f0 = funs[0][0]
        if type(f0).__name__ != "bndfun":
            return sol
        onefun = ml.ml_getfield(f0, "onefun")
        if not isinstance(onefun, chebtech2_v5):
            return sol
        coeffs = np.asarray(ml.ml_getfield(onefun, "coeffs"), dtype=np.float64)
        if coeffs.ndim != 2 or coeffs.shape[1] != 1 or np.iscomplexobj(coeffs):
            return sol
        return Chebfun(domain=(float(dom[0]), float(dom[1])), tech=chebtech2_from_coeffs(coeffs))
    except Exception:
        return sol


def _normalize_domain_arg(a: Any, b: Any) -> Any:
    if b is None:
        arr = np.asarray(ml.ml_array(a), dtype=np.float64).ravel()
        if arr.size >= 2:
            return ml.ml_array(arr.reshape((1, -1)))
        return ml.ml_array(np.array([[-1.0, 1.0]], dtype=np.float64))
    return ml.ml_array(
        np.array([[float(ml.ml_scalar(a)), float(ml.ml_scalar(b))]], dtype=np.float64)
    )


class Chebop(ml.MatlabObject):
    """MATLAB- & Python-compatible 1D ``chebop`` backed by translated ``@chebop``."""

    def __init__(
        self,
        a: Any = -1.0,
        b: Any = None,
        *,
        op: Callable[..., Any] | None = None,
        lbc: Any = None,
        rbc: Any = None,
        bc: Any = None,
        init: Any = None,
    ) -> None:
        if isinstance(a, chebop_v5):
            v5 = a
        elif callable(a) and op is None:
            op = a
            dom_arr = (
                ml.ml_array(np.array([[-1.0, 1.0]], dtype=np.float64))
                if b is None
                else _normalize_domain_arg(b, None)
            )
            v5 = chebop_v5(dom_arr)
        else:
            dom_arr = _normalize_domain_arg(a, b)
            v5 = chebop_v5(dom_arr)

        if op is not None:
            v5 = ml.ml_setfield(v5, "op", op)
        if lbc is not None:
            v5 = ml.ml_setfield(v5, "lbc", _to_v5_arg(lbc))
        if rbc is not None:
            v5 = ml.ml_setfield(v5, "rbc", _to_v5_arg(rbc))
        if bc is not None:
            v5 = ml.ml_setfield(v5, "bc", _to_v5_arg(bc))
        if init is not None:
            v5 = ml.ml_setfield(v5, "init", _to_v5_arg(init))
        object.__setattr__(self, "_v5", v5)

    def _get_v5(self) -> Any:
        return object.__getattribute__(self, "_v5")

    @property
    def domain(self) -> Any:
        dom = np.asarray(ml.ml_getfield(self._get_v5(), "domain"), dtype=np.float64).ravel()
        if dom.size == 2:
            return (float(dom[0]), float(dom[1]))
        return dom.reshape((1, -1))

    @domain.setter
    def domain(self, val: Any) -> None:
        dom_arr = _normalize_domain_arg(val, None)
        object.__setattr__(self, "_v5", ml.ml_setfield(self._get_v5(), "domain", dom_arr))

    def __getattr__(self, name: str) -> Any:
        v5 = self._get_v5()
        if name in ("op", "lbc", "rbc", "bc", "init", "maxnorm", "numVars", "scale"):
            return ml.ml_getfield(v5, name, False)
        return getattr(v5, name)

    def __setattr__(self, name: str, value: Any) -> None:
        if name == "_v5":
            object.__setattr__(self, name, value)
            return
        if name == "domain":
            dom_arr = _normalize_domain_arg(value, None)
            object.__setattr__(self, "_v5", ml.ml_setfield(self._get_v5(), "domain", dom_arr))
            return
        v5 = ml.ml_setfield(self._get_v5(), name, _to_v5_arg(value))
        object.__setattr__(self, "_v5", v5)

    def copy(self) -> Chebop:
        cloned = object.__new__(Chebop)
        object.__setattr__(cloned, "_v5", ml.ml_copy(self._get_v5()))
        return cloned

    def solve(self, rhs: Any = 0.0, *extra: Any, pref: Any = None) -> Any:
        """Solve ``L[u] = rhs`` (BVP, nonlinear BVP, periodic BVP, system, or IVP)."""
        args: list[Any] = [_to_v5_arg(rhs), *extra]
        if pref is not None:
            args.append(pref)
        sol = ml.ml_mldivide(self._get_v5(), *args)
        if isinstance(sol, tuple):
            return tuple(_maybe_wrap_phase5_chebfun(s) for s in sol)
        return _maybe_wrap_phase5_chebfun(sol)

    def mldivide(self, rhs: Any = 0.0, *extra: Any) -> Any:
        return self.solve(rhs, *extra)

    def __mldivide__(self, rhs: Any) -> Any:
        return self.solve(rhs)

    def eigs(self, *args: Any) -> Any:
        """Compute eigenvalues (and eigenfunctions when ``nargout == 2``) of this operator."""
        return ml.eigs(self._get_v5(), *args)

    def expm(self, t: Any, u0: Any, *args: Any) -> Any:
        """Compute operator exponential ``expm(L, t, u0)``."""
        return ml.expm(self._get_v5(), t, _to_v5_arg(u0), *args)

    def linearize(self, *args: Any) -> Any:
        return ml.ml_dispatch("linearize", self._get_v5(), *(_to_v5_arg(a) for a in args))

    def __call__(self, *args: Any) -> Any:
        return ml.feval(self._get_v5(), *(_to_v5_arg(a) for a in args))

    def __repr__(self) -> str:
        dom = np.asarray(ml.ml_getfield(self._get_v5(), "domain"), dtype=np.float64).ravel()
        dom_str = f"[{dom[0]:g}, {dom[-1]:g}]" if dom.size >= 2 else "[]"
        return f"chebop on {dom_str}"


def chebop(a: Any = -1.0, b: Any = None, **kwargs: Any) -> Chebop:
    """MATLAB-compatible constructor ``chebop(a, b)``, ``chebop([a, b])``, or ``chebop(op)``."""
    return Chebop(a, b, **kwargs)

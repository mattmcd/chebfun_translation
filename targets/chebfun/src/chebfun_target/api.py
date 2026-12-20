"""Thin SymPy/MATLAB-like Python facade on top of translated Chebfun classes.

Supports both the full 1D bundle (``full1d``) and the compact ``lite`` Pyodide bundle
via lazy imports of optional translated classes and approximation functions.

Example::

    import chebfun_target as cb

    x = cb.var("x", [0, 1])
    f = cb.sin(5 * x) + x**2
    df = cb.diff(f)
    area = cb.sum(f)
    r = cb.roots(f)

    # Piecewise splitting, periodic trig, quasimatrix QR/SVD & AAA rational approx:
    g = cb.chebfun(lambda x: cb.abs(x), [-1, 1], splitting=True)
    h = cb.chebfun(lambda x: cb.exp(cb.sin(3.141592653589793 * x)), [-1, 1], trig=True)
    r_aaa, poles, res, zeros = cb.aaa(cb.tan, [-1, 1])

    L = cb.chebop(lambda u: cb.diff(u, 2) - u, [0, 1], lbc=1.0, rbc=0.0)
    u = L.solve(0.0)
"""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebfun import Chebfun
from chebfun_target.chebop import Chebop, chebop

if TYPE_CHECKING:
    from chebfun_target.translated.adchebfun import adchebfun
    from chebfun_target.translated.bary import bary
    from chebfun_target.translated.barymat import barymat
    from chebfun_target.translated.baryWeights import baryWeights
    from chebfun_target.translated.chebcolloc2 import chebcolloc2
    from chebfun_target.translated.chebfun import chebfun as chebfun_v5
    from chebfun_target.translated.chebmatrix import chebmatrix
    from chebfun_target.translated.chebop import chebop as chebop_v5
    from chebfun_target.translated.cumsummat import cumsummat
    from chebfun_target.translated.deltafun import deltafun
    from chebfun_target.translated.diffmat import diffmat
    from chebfun_target.translated.functionalBlock import functionalBlock
    from chebfun_target.translated.hermpts import hermpts
    from chebfun_target.translated.intmat import intmat
    from chebfun_target.translated.jacpts import jacpts
    from chebfun_target.translated.lagpts import lagpts
    from chebfun_target.translated.lebesgue import lebesgue
    from chebfun_target.translated.legpts import legpts
    from chebfun_target.translated.linop import linop
    from chebfun_target.translated.minimax import minimax
    from chebfun_target.translated.operatorBlock import operatorBlock
    from chebfun_target.translated.padeapprox import padeapprox
    from chebfun_target.translated.randnfun import randnfun
    from chebfun_target.translated.treeVar import treeVar
    from chebfun_target.translated.trigBary import trigBary
    from chebfun_target.translated.trigcolloc import trigcolloc
    from chebfun_target.translated.trigpts import trigpts
    from chebfun_target.translated.trigspec import trigspec
    from chebfun_target.translated.trigtech import trigtech
    from chebfun_target.translated.ultraS import ultraS


_LAZY_EXPORTS: dict[str, tuple[str, str]] = {
    "adchebfun": ("chebfun_target.translated.adchebfun", "adchebfun"),
    "bary": ("chebfun_target.translated.bary", "bary"),
    "baryWeights": ("chebfun_target.translated.baryWeights", "baryWeights"),
    "barymat": ("chebfun_target.translated.barymat", "barymat"),
    "chebcolloc2": ("chebfun_target.translated.chebcolloc2", "chebcolloc2"),
    "chebfun_v5": ("chebfun_target.translated.chebfun", "chebfun"),
    "chebmatrix": ("chebfun_target.translated.chebmatrix", "chebmatrix"),
    "chebop_v5": ("chebfun_target.translated.chebop", "chebop"),
    "cumsummat": ("chebfun_target.translated.cumsummat", "cumsummat"),
    "deltafun": ("chebfun_target.translated.deltafun", "deltafun"),
    "diffmat": ("chebfun_target.translated.diffmat", "diffmat"),
    "functionalBlock": ("chebfun_target.translated.functionalBlock", "functionalBlock"),
    "hermpts": ("chebfun_target.translated.hermpts", "hermpts"),
    "intmat": ("chebfun_target.translated.intmat", "intmat"),
    "jacpts": ("chebfun_target.translated.jacpts", "jacpts"),
    "lagpts": ("chebfun_target.translated.lagpts", "lagpts"),
    "lebesgue": ("chebfun_target.translated.lebesgue", "lebesgue"),
    "legpts": ("chebfun_target.translated.legpts", "legpts"),
    "linop": ("chebfun_target.translated.linop", "linop"),
    "minimax": ("chebfun_target.translated.minimax", "minimax"),
    "operatorBlock": ("chebfun_target.translated.operatorBlock", "operatorBlock"),
    "padeapprox": ("chebfun_target.translated.padeapprox", "padeapprox"),
    "randnfun": ("chebfun_target.translated.randnfun", "randnfun"),
    "treeVar": ("chebfun_target.translated.treeVar", "treeVar"),
    "trigBary": ("chebfun_target.translated.trigBary", "trigBary"),
    "trigcolloc": ("chebfun_target.translated.trigcolloc", "trigcolloc"),
    "trigpts": ("chebfun_target.translated.trigpts", "trigpts"),
    "trigspec": ("chebfun_target.translated.trigspec", "trigspec"),
    "trigtech": ("chebfun_target.translated.trigtech", "trigtech"),
    "ultraS": ("chebfun_target.translated.ultraS", "ultraS"),
}


def _resolve_lazy(name: str) -> Any:
    mod_name, attr_name = _LAZY_EXPORTS[name]
    try:
        mod = importlib.import_module(mod_name)
    except ModuleNotFoundError as exc:
        msg = (
            f"'{name}' is not available in the compact 'lite' bundle. "
            "Load the 'full1d' bundle (chebfun_full1d.zip) to enable it."
        )
        raise RuntimeError(msg) from exc
    return getattr(mod, attr_name)


def __getattr__(name: str) -> Any:
    if name in _LAZY_EXPORTS:
        val = _resolve_lazy(name)
        globals()[name] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


def chebfun(
    op: Any = None,
    domain: Any = (-1.0, 1.0),
    *args: Any,
    splitting: bool = False,
    trig: bool = False,
    tol: float | None = None,
) -> Any:
    """Construct a 1D Chebfun on *domain* (supports smooth, piecewise splitting, and periodic trig).

    Passes through to the full translated ``@chebfun`` class whenever ``splitting=True``,
    ``trig=True``, multi-breakpoint domains, or MATLAB-style option strings (e.g. ``'splitting'``,
    ``'trig'``, ``'coeffs'``) are supplied.
    """
    use_v5 = splitting or trig or bool(args)
    if not use_v5 and isinstance(domain, str):
        use_v5 = True
    if not use_v5 and not isinstance(domain, str):
        dom_arr = np.asarray(domain, dtype=np.float64).ravel()
        if dom_arr.size != 2 or not np.all(np.isfinite(dom_arr)):
            use_v5 = True

    if use_v5:
        v5_cls = _resolve_lazy("chebfun_v5")
        call_args: list[Any] = [op]
        if isinstance(domain, str):
            call_args.append(domain)
        elif domain is not None:
            call_args.append(ml.ml_array(np.asarray(domain, dtype=np.float64).reshape((1, -1))))
        call_args.extend(args)
        if splitting:
            call_args.extend(["splitting", "on"])
        if trig:
            call_args.append("trig")
        if tol is not None:
            call_args.extend(["eps", float(tol)])
        return v5_cls(*call_args)

    return Chebfun(op, domain, tol=tol)


def var(
    name: str = "x",
    domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
) -> Chebfun:
    """Create the identity Chebfun variable (e.g. ``x = cb.var('x', [0, 1])``)."""
    _ = name  # Reserved for future symbolic/display labels
    return Chebfun("x", domain)


def aaa(*args: Any) -> Any:
    """AAA rational approximation (delegates to translated ``aaa.m``)."""
    from chebfun_target.translated.aaa import aaa as _aaa

    return _aaa(*args)


def aaatrig(*args: Any) -> Any:
    """Trigonometric AAA rational approximation (delegates to translated ``aaatrig.m``)."""
    from chebfun_target.translated.aaatrig import aaatrig as _aaatrig

    return _aaatrig(*args)


def diff(f: Any, k: int = 1) -> Any:
    return ml.diff(f, k)


def cumsum(f: Any) -> Any:
    return ml.cumsum(f)


def sum(f: Any) -> Any:
    return ml.sum(f)


def roots(f: Any, *args: Any) -> Any:
    return ml.roots(f, *args)


def minandmax(f: Any, *args: Any) -> Any:
    return ml.minandmax(f, *args)


def norm(f: Any, p: Any = 2) -> Any:
    return ml.norm(f, p)


def qr(f: Any, *args: Any) -> Any:
    return ml.qr(f, *args)


def svd(f: Any, *args: Any) -> Any:
    return ml.svd(f, *args)


def conv(f: Any, g: Any, *args: Any) -> Any:
    return ml.conv(f, g, *args)


def eigs(op: Any, *args: Any) -> Any:
    if isinstance(op, Chebop):
        return op.eigs(*args)
    return ml.eigs(op, *args)


def expm(op: Any, *args: Any) -> Any:
    if isinstance(op, Chebop):
        return op.expm(*args)
    return ml.expm(op, *args)


def sin(x: Any) -> Any:
    return ml.sin(x)


def cos(x: Any) -> Any:
    return ml.cos(x)


def tan(x: Any) -> Any:
    return ml.tan(x)


def exp(x: Any) -> Any:
    return ml.exp(x)


def log(x: Any) -> Any:
    return ml.log(x)


def sqrt(x: Any) -> Any:
    return ml.sqrt(x)


def abs(x: Any) -> Any:
    return ml.abs(x)


def sign(x: Any) -> Any:
    return ml.sign(x)


def sinh(x: Any) -> Any:
    return ml.sinh(x)


def cosh(x: Any) -> Any:
    return ml.cosh(x)


def tanh(x: Any) -> Any:
    return ml.tanh(x)


__all__ = [
    "Chebfun",
    "Chebop",
    "aaa",
    "aaatrig",
    "abs",
    "adchebfun",
    "bary",
    "baryWeights",
    "barymat",
    "chebcolloc2",
    "chebfun",
    "chebfun_v5",
    "chebmatrix",
    "chebop",
    "chebop_v5",
    "conv",
    "cos",
    "cosh",
    "cumsum",
    "cumsummat",
    "deltafun",
    "diff",
    "diffmat",
    "eigs",
    "exp",
    "expm",
    "functionalBlock",
    "hermpts",
    "intmat",
    "jacpts",
    "lagpts",
    "lebesgue",
    "legpts",
    "linop",
    "log",
    "minandmax",
    "minimax",
    "norm",
    "operatorBlock",
    "padeapprox",
    "qr",
    "randnfun",
    "roots",
    "sign",
    "sin",
    "sinh",
    "sqrt",
    "sum",
    "svd",
    "tan",
    "tanh",
    "treeVar",
    "trigBary",
    "trigcolloc",
    "trigpts",
    "trigspec",
    "trigtech",
    "ultraS",
    "var",
]

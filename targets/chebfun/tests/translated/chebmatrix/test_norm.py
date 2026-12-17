"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    A = ml.ml_vertcat(f, g, h)
    chebA = chebfun(A)
    tol = ml.ml_mtimes(ml.ml_mtimes(2, ml.eps), ml.ml_dispatch('vscale', chebA))
    norm2 = 2.372100421113536830
    normInf = 2.718281828459046
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.norm(A), norm2)), 1)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.norm(A, 'fro'), norm2)), 2)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.norm(A, 2), norm2)), 3)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.norm(A, ml.inf), normInf)), 4)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.norm(A, 'inf'), normInf)), 5)
    pass_ = ml.ml_lt(err, tol)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    exact = ml.sqrt(ml.ml_mrdivide(4, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), exact)), tol), 1)
    exact = 1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'inf'), exact)), tol), 2)
    exact = ml.ml_mpower(ml.ml_mrdivide(4, 5), ml.ml_mrdivide(1, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 4), exact)), tol), 3)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_mtimes(1j, x)), '@(x,y)1i*x'))
    exact = ml.sqrt(ml.ml_mrdivide(4, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), exact)), tol), 4)
    exact = 1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'inf'), exact)), tol), 5)
    exact = ml.ml_mpower(ml.ml_mrdivide(4, 5), ml.ml_mrdivide(1, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 4), exact)), tol), 6)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.ml_times(x, y))), '@(x,y)exp(x.*y)'))
    exact = 2.236768845167052
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), exact)), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'fro'), exact)), tol), 8)
    exact = 2.119814813637055
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 2), exact)), tol), 7)
    exact = 2.925303491814361
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'nuc'), exact)), tol), 8)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_univariate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_univariate(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 1), u)), '@(u)diff(u,2,1)+u'))
    N = ml.ml_setfield(N, 'dbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    u = ml.ml_mldivide(N, 0)
    L = chebop(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2), u)), '@(u)diff(u,2)+u'))
    L = ml.ml_setfield(L, 'lbc', 1)
    L = ml.ml_setfield(L, 'rbc', 1)
    v = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(u), 1), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, 0, ml.ML_COLON), v)), tol), 2)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 2), u)), '@(u)diff(u,2,2)+u'))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    u = ml.ml_mldivide(N, 0)
    L = chebop(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2), u)), '@(u)diff(u,2)+u'))
    L = ml.ml_setfield(L, 'lbc', 1)
    L = ml.ml_setfield(L, 'rbc', 1)
    v = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(u), 1), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, 0), ml.ml_transpose(v))), tol), 4)
    return pass_

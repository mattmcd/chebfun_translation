"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_pantograph.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_pantograph(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    tol = 1e-10
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', 'values')
    x = chebfun('x', ml.ml_horzcat(0, 2))
    N = chebop((lambda x, u: ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mrdivide(x, 2)))), ml.ml_horzcat(0, 2))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mrdivide(x, 2)))), tol), 1)
    N = chebop((lambda x, u: ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, u))), ml.ml_horzcat(0, 2))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, u))), tol), 2)
    x = chebfun('x', ml.ml_horzcat(0, 2))
    N = chebop((lambda x, u: ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mtimes(0.5, ml.diff(u))))), ml.ml_horzcat(0, 2))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mtimes(0.5, ml.diff(u))))), tol), 3)
    N = chebop((lambda x, u: ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mtimes(x, ml.ml_mpower(u, 2))))), ml.ml_horzcat(0, 2))
    N = ml.ml_setfield(N, 'lbc', 0.1)
    N = ml.ml_setfield(N, 'rbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 2), ml.ml_get(u, ml.ml_mtimes(x, ml.ml_mpower(u, 2))))), ml.ml_mtimes(100, tol)), 4)
    return pass_

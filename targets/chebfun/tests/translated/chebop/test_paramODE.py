"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_paramODE.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_paramODE(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(pref, 'bvpTol'))
    x = chebfun('x')
    N = chebop((lambda x, u, a: ml.ml_add(ml.ml_add(ml.ml_times(x, u), ml.ml_mtimes(0.001, ml.diff(u, 2))), a)))
    N = ml.ml_setfield(N, 'lbc', (lambda u, a: ml.ml_vertcat(ml.ml_add(ml.ml_add(u, a), 1), ml.diff(u))))
    N = ml.ml_setfield(N, 'rbc', (lambda u, a: ml.ml_sub(u, 1)))
    u = ml.ml_mldivide(N, chebfun(0), pref)
    res1 = ml.ml_get(N, x, u)
    N = chebop((lambda x, u, a: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_times(x, u), ml.ml_mtimes(0.001, ml.diff(u, 2))), a), ml.diff(a))))
    N = ml.ml_setfield(N, 'lbc', (lambda u, a: ml.ml_vertcat(ml.ml_add(ml.ml_add(u, a), 1), ml.diff(u))))
    N = ml.ml_setfield(N, 'rbc', (lambda u, a: ml.ml_sub(u, 1)))
    v = ml.ml_mldivide(N, ml.ml_vertcat(chebfun(0), chebfun(0)), pref)
    res2 = ml.ml_get(N, x, v)
    err = ml.ml_set(err, ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(res1), ml.norm(ml.ml_cell_get(res2, 1))), ml.norm(ml.ml_sub(ml.ml_cell_get(u, 1), ml.ml_cell_get(v, 1)))), ml.norm(ml.ml_sub(ml.ml_cell_get(u, 2), ml.ml_cell_get(v, 2)))), 1)
    x = chebfun('x')
    N = chebop((lambda x, u, v, a, b: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_times(x, v), ml.ml_mtimes(0.001, ml.diff(u, 2))), a), ml.ml_mtimes(2, b)), ml.ml_sub(ml.ml_add(a, ml.diff(v)), u))), ml.ml_horzcat(ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'lbc', (lambda u, v, a, b: ml.ml_vertcat(ml.ml_add(u, a), ml.diff(u))))
    N = ml.ml_setfield(N, 'rbc', (lambda u, v, a, b: ml.ml_vertcat(u, ml.ml_sub(ml.diff(u), a), ml.ml_sub(v, b))))
    rhs = ml.ml_vertcat(ml.sin(x), x)
    u = ml.ml_mldivide(N, rhs, pref)
    res = ml.ml_sub(ml.ml_get(N, x, u), rhs)
    res1 = ml.ml_cell_get(res, 1)
    res2 = ml.ml_cell_get(res, 2)
    err = ml.ml_set(err, ml.ml_add(ml.norm(res1, ml.inf), ml.norm(res2, ml.inf)), 2)
    pass_ = ml.ml_lt(err, tol)
    return pass_

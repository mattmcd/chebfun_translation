"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_paramODE_nonlin_C2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_paramODE_nonlin_C2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(pref, 'bvpTol'))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(1), 1))
    N = chebop((lambda x, u, a: ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), u), ml.ml_mtimes(0.1, ml.diff(u, 2))), ml.ml_times(a, ml.exp(u)))))
    N = ml.ml_setfield(N, 'lbc', (lambda u, a: ml.ml_vertcat(ml.ml_add(ml.ml_add(u, a), 1), ml.diff(u))))
    N = ml.ml_setfield(N, 'rbc', (lambda u, a: ml.ml_sub(u, 1)))
    N = ml.ml_setfield(N, 'init', ml.ml_vertcat(x, ml.ml_neg(1)))
    u = ml.ml_mldivide(N, chebfun(0), pref)
    res = ml.ml_get(N, x, u)
    Nlbc = ml.ml_get(ml.ml_getfield(N, 'lbc', False), ml.ml_cell_get(u, 1), ml.ml_cell_get(u, 2))
    Nrbc = ml.ml_get(ml.ml_getfield(N, 'rbc', False), ml.ml_cell_get(u, 1), ml.ml_cell_get(u, 2))
    err = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(res), ml.ml_get(ml.ml_cell_get(Nlbc, 1), ml.ml_neg(1))), ml.ml_get(ml.ml_cell_get(Nlbc, 2), ml.ml_neg(1))), ml.ml_get(Nrbc, 1))
    pass_ = ml.ml_lt(err, tol)
    return pass_

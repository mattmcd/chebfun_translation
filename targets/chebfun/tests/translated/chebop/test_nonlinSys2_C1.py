"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_nonlinSys2_C1.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_nonlinSys2_C1(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    x = chebfun('x', d)
    f = ml.ml_vertcat(ml.ml_mtimes(0, x), ml.ml_mtimes(0, x))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    A = chebop((lambda x, u: ml.ml_vertcat(ml.ml_add(ml.ml_sub(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 2), 2)), ml.ml_power(ml.ml_cell_get(u, 1), 2)), ml.ml_add(ml.diff(ml.ml_cell_get(u, 1)), ml.sin(ml.ml_cell_get(u, 2))))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_sub(ml.ml_cell_get(u, 1), 1)))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.ml_vertcat(ml.ml_sub(ml.ml_cell_get(u, 2), ml.ml_mrdivide(1, 2)), ml.diff(ml.ml_cell_get(u, 2)))))
    u = ml.ml_mldivide(A, f, pref)
    err1 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = chebfun(ml.ml_get(ml.ml_getfield(A, 'rbc', False), u))
    err2 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err1, tol), 1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err2, tol)), 2)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_nonlinSysDampingBreaks_C1.m via matlab-backends (NumPy)."""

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

def test_nonlinSysDampingBreaks_C1(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), 0, ml.pi)
    x = chebfun('x', d)
    f = ml.ml_vertcat(ml.ml_mtimes(0, x), ml.ml_mtimes(0, x))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    A = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_sub(u, ml.diff(v, 2)), ml.ml_add(ml.diff(u, 2), ml.cos(v)))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, ml.ml_mrdivide(1, 2)), ml.ml_add(v, ml.ml_mrdivide(1, 4)))))
    A = ml.ml_setfield(A, 'rbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(v, ml.ml_mrdivide(1, 4)), ml.ml_add(u, ml.ml_mrdivide(1, 2)))))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'solvebvp', A, f, pref)
    u1 = _out_0
    u2 = _out_1
    info = _out_2
    bcFunLeft = chebfun(ml.ml_get(ml.ml_getfield(A, 'lbc', False), u1, u2))
    bcFunRight = chebfun(ml.ml_get(ml.ml_getfield(A, 'rbc', False), u1, u2))
    u1jump = ml.ml_dispatch('jump', u1, 0)
    u2jump = ml.ml_dispatch('jump', u2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_getfield(info, 'error')), tol), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))), tol))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(u1jump), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(u2jump), tol))), 3)
    return pass_

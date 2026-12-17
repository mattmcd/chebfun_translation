"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_carrier_C1.m via matlab-backends (NumPy)."""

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

def test_carrier_C1(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    pref = ml.ml_setfield(pref, 'bvpTol', tol)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    N = chebop((lambda x, u: ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_times(0.01, ml.diff(u, 2)), ml.ml_times(ml.ml_times(2, ml.ml_sub(1, ml.ml_power(x, 2))), u)), ml.ml_power(u, 2)), 1)), dom)
    rhs = 0
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_get(u, ml.ml_neg(1)), ml.ml_get(u, 1))))
    x = chebfun((lambda x: x), dom)
    N = ml.ml_setfield(N, 'init', ml.ml_times(ml.ml_times(2, ml.ml_sub(ml.ml_power(x, 2), 1)), ml.ml_sub(1, ml.ml_rdivide(2, ml.ml_add(1, ml.ml_times(20, ml.ml_power(x, 2)))))))
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    xx = ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(1), 1, 0.25))
    hiquality_ans = ml.ml_vertcat(0, ml.ml_neg(1.487429807540814), ml.ml_neg(1.785617248281071), 1.572366197526305, ml.ml_neg(1.539652044363185), 1.572366197526230, ml.ml_neg(1.785617248281089), ml.ml_neg(1.487429807540795), 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, xx), hiquality_ans)), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(u, ml.ml_horzcat(ml.ml_neg(1), 1))), tol), 2)
    return pass_

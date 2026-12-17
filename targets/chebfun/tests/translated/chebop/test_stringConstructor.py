"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_stringConstructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_stringConstructor(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    L1 = ml.ml_empty()
    L2 = ml.ml_empty()
    N1 = ml.ml_empty()
    N2 = ml.ml_empty()
    L1 = chebop('u``+u', ml.ml_horzcat(0, 5))
    L1 = ml.ml_setfield(L1, 'lbc', 1)
    L1 = ml.ml_setfield(L1, 'rbc', 2)
    u1 = ml.ml_mldivide(L1, 0)
    L2 = chebop((lambda u: ml.ml_add(ml.diff(u, 2), u)), ml.ml_horzcat(0, 5))
    L2 = ml.ml_setfield(L2, 'lbc', 1)
    L2 = ml.ml_setfield(L2, 'rbc', 2)
    u2 = ml.ml_mldivide(L2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0), 1)
    L1 = chebop('u``+x*u', ml.ml_horzcat(0, 5))
    L1 = ml.ml_setfield(L1, 'lbc', 1)
    L1 = ml.ml_setfield(L1, 'rbc', 2)
    u1 = ml.ml_mldivide(L1, 0)
    L2 = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(x, u))), ml.ml_horzcat(0, 5))
    L2 = ml.ml_setfield(L2, 'lbc', 1)
    L2 = ml.ml_setfield(L2, 'rbc', 2)
    u2 = ml.ml_mldivide(L2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0), 2)
    ml.tic()
    N1 = chebop('u``+sin(u)', ml.ml_horzcat(0, 5))
    N1 = ml.ml_setfield(N1, 'lbc', 1)
    N1 = ml.ml_setfield(N1, 'rbc', 2)
    u1 = ml.ml_mldivide(N1, 0)
    N2 = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.sin(u))), ml.ml_horzcat(0, 5))
    N2 = ml.ml_setfield(N2, 'lbc', 1)
    N2 = ml.ml_setfield(N2, 'rbc', 2)
    u2 = ml.ml_mldivide(N2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0), 3)
    N1 = chebop('u``+x*sin(u)', ml.ml_horzcat(0, 5))
    N1 = ml.ml_setfield(N1, 'lbc', 1)
    N1 = ml.ml_setfield(N1, 'rbc', 2)
    u1 = ml.ml_mldivide(N1, 0)
    N2 = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(x, ml.sin(u)))), ml.ml_horzcat(0, 5))
    N2 = ml.ml_setfield(N2, 'lbc', 1)
    N2 = ml.ml_setfield(N2, 'rbc', 2)
    u2 = ml.ml_mldivide(N2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0), 4)
    return pass_

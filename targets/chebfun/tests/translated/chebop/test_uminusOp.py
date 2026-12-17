"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_uminusOp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_uminusOp(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    L = chebop((lambda y: ml.ml_sub(ml.diff(y), 1)), ml.ml_horzcat(0, 1))
    L = ml.ml_setfield(L, 'lbc', 0)
    y = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(y, 1), 1), 1)
    L = ml.ml_setfield(L, 'op', (lambda y: ml.ml_add(ml.ml_neg(ml.diff(y)), 1)))
    L = ml.ml_setfield(L, 'lbc', 0)
    y = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(y, 1), 1), 2)
    L = ml.ml_setfield(L, 'op', (lambda y: ml.ml_add(ml.ml_mtimes(ml.ml_neg(1), ml.diff(y)), 1)))
    y = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(y, 1), 1), 3)
    L = ml.ml_setfield(L, 'op', (lambda y: ml.ml_sub(1, ml.diff(y))))
    y = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(y, 1), 1), 4)
    return pass_

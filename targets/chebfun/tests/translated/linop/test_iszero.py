"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero() -> Any:
    pass_ = ml.ml_empty()
    d = domain(0, 1)
    I = ml.eye(d)
    D = ml.diff(d)
    Z = ml.zeros(d)
    A = ml.ml_vertcat(ml.ml_horzcat(I, D), ml.ml_horzcat(I, Z))
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(A, 'iszero'), ml.ml_vertcat(ml.ml_horzcat(0, 0), ml.ml_horzcat(0, 1))))), 1)
    B1 = ml.ml_add(I, Z)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(B1, 'iszero')), 2)
    B2 = ml.ml_add(ml.ml_horzcat(I, Z), ml.ml_horzcat(I, D))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_getfield(B2, 'iszero'))), 3)
    B3 = ml.ml_add(ml.ml_horzcat(Z, Z), ml.ml_horzcat(Z, D))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(B3, 'iszero'), ml.ml_horzcat(1, 0))), 4)
    C1 = ml.ml_mtimes(I, ml.ml_horzcat(D, Z))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(C1, 'iszero'), ml.ml_horzcat(0, 1))), 5)
    C2 = ml.ml_mtimes(ml.ml_vertcat(I, I), Z)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(C2, 'iszero'), ml.ml_vertcat(1, 1))), 6)
    E1 = ml.ml_mtimes(D, 0)
    pass_ = ml.ml_set(pass_, ml.ml_getfield(E1, 'iszero'), 7)
    E2 = ml.ml_add(Z, 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(E2, 'iszero')), 8)
    return pass_

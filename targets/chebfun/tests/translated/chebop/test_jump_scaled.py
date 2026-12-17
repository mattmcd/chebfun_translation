"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_jump_scaled.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jump_scaled() -> Any:
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    A = chebop((lambda x, u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), u), x)), ml.ml_horzcat(ml.ml_neg(1), 1))
    A = ml.ml_setfield(A, 'lbc', 0.2)
    A = ml.ml_setfield(A, 'rbc', 0)
    A = ml.ml_setfield(A, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_sub(ml.ml_get(u, 0.1, 'left'), ml.ml_mtimes(4, ml.ml_get(u, 0.1, 'right'))), 2.2), ml.ml_dispatch('jump', ml.diff(u), 0.1, 1))))
    u = ml.ml_mldivide(A, 0)
    pass_ = ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_sub(ml.ml_get(u, 0.1, 'left'), ml.ml_mtimes(4, ml.ml_get(u, 0.1, 'right'))), 2.2)), 1e-10)
    return pass_

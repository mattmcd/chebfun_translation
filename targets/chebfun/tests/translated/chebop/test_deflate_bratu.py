"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_deflate_bratu.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deflate_bratu(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(2, ml.exp(u)))), ml.ml_horzcat(0, 1), 0, 0)
    r0 = ml.ml_mldivide(N, 0)
    Ndef = ml.ml_dispatch('deflate', N, r0, 1, 0)
    r1 = ml.ml_mldivide(Ndef, 0)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, r0)), 1e-8)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, r1)), 1e-8))), 1, 1)
    pass_ = ml.ml_set(pass_, ml.ml_gt(ml.norm(ml.ml_sub(r0, r1)), 1), 1, 2)
    return pass_

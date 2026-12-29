"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_emptyObjects.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_emptyObjects() -> Any:
    pass_ = ml.ml_empty()
    f = chebfun3()
    try:
        ml.ml_add(f, f)
        ml.ml_mtimes(2, f)
        ml.ml_mtimes(f, 2)
        ml.ml_power(f, 2)
        ml.ml_power(2, f)
        ml.ml_power(f, f)
        ml.sqrt(f)
        ml.sum(f)
        ml.ml_dispatch('sum2', f)
        ml.ml_dispatch('sum3', f)
        ml.integral(f)
        ml.diff(f)
        ml.sin(f)
        ml.cos(f)
        ml.sinh(f)
        ml.ml_add(ml.ml_power(f, f), f)
        ml.ml_dispatch('tucker', f)
        ml.mean(f)
        ml.ml_dispatch('max3', f)
        ml.norm(f)
        ml.ml_dispatch('minandmax3', f)
        ml.permute(f)
        pass_ = 1
    except Exception:
        pass_ = 0
    return pass_

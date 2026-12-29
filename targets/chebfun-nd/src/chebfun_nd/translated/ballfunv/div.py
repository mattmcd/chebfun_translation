"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/div.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def div(v: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    f = ml.ml_dispatch('divergence', v)
    return f

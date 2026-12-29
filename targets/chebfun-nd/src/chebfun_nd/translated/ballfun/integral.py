"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(f: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    I = ml.ml_dispatch('sum3', f)
    return I

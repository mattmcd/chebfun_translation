"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/getVals2CoeffsTransform.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getVals2CoeffsTransform(_unused_0: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    F = ml.ml_anon((lambda u: ml.fftn(u)), '@(u)fftn(u)')
    return F

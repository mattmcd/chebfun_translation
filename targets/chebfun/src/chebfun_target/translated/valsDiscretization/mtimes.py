"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    C = ml.ml_mtimes(A, B)
    return C

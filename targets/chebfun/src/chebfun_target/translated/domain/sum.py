"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(d: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    S = linop(functionalBlock.sum(ml.double(d)))
    return S

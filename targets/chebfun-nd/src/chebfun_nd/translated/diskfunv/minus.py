"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minus(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    F = ml.ml_add(F, ml.ml_neg(G))
    return F

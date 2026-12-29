"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/vort.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vort(F: Any = _UNSET) -> Any:
    V = ml.ml_empty()
    V = ml.ml_dispatch('vorticity', F)
    return V

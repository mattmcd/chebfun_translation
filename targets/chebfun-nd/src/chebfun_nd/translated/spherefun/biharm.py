"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/biharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def biharm(f: Any = _UNSET) -> Any:
    biharmF = ml.ml_empty()
    biharmF = ml.ml_dispatch('laplacian', ml.ml_dispatch('laplacian', f))
    return biharmF

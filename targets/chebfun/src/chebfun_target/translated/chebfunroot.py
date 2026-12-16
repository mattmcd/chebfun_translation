"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebfunroot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfunroot() -> Any:
    out = ml.ml_empty()
    out = ml.fileparts(ml.which('chebfunroot'))
    return out

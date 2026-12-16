"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/define.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def define(f: Any = _UNSET, s: Any = _UNSET, v: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:CHEBFUN:define:deprecated', 'CHEBFUN/DEFINE is deprecated. Use DEFINEPOINT or DEFINEINTERVAL.')
    return f

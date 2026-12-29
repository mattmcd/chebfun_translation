"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:SPHEREFUN:RESTRICT:fail', 'The domain of a spherefun cannot be restricted.')
    return f

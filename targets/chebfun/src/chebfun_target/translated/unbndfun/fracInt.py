"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(f: Any = _UNSET, mu: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:UNBNDFUN:fracInt:noSupport', 'Fractional integrals on unbounded domains are not yet supported.')
    return f

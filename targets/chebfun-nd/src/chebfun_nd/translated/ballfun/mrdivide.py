"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(f: Any = _UNSET, c: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.ml_mtimes(f, ml.ml_mrdivide(1, c))
    return g

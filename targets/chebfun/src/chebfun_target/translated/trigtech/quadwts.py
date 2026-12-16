"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/quadwts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quadwts(n: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    w = ml.ml_mtimes(ml.ml_mrdivide(2, n), ml.ones(1, n))
    return w

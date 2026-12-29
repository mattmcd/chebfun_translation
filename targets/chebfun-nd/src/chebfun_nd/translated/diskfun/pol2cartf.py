"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/pol2cartf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pol2cartf(f: Any = _UNSET, th: Any = _UNSET, r: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.feval(f, ml.ml_times(r, ml.cos(th)), ml.ml_times(r, ml.sin(th)))
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/std3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def std3(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    h = ml.ml_sub(f, ml.ml_dispatch('mean3', f))
    v = ml.sqrt(ml.ml_dispatch('mean3', ml.ml_times(h, ml.conj(h))))
    return v

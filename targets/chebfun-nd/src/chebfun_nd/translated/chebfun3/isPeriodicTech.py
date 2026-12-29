"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/isPeriodicTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isPeriodicTech(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_and(ml.ml_and(ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'cols')), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'rows'))), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'tubes')))
    return out

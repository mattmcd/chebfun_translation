"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/isPeriodicTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isPeriodicTech(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(f, 'nComponents'))):
        out = ml.ml_set_cow(out, ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'components', False), j)), j)
    out = ml.all(out)
    return out

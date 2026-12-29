"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/thresholdBreakpointValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def thresholdBreakpointValues(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    breakVals = ml.ml_empty()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        breakVals = ml.ml_getfield(ml.ml_get(f, k), 'pointValues')
        breakVals = ml.ml_set_cow(breakVals, 0, ml.ml_lt(ml.abs(breakVals), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_get(f, k))), ml.eps)))
        _nested_tmp = ml.ml_setfield(ml.ml_get(f, k), 'pointValues', breakVals)
        f = ml.ml_set_cow(f, _nested_tmp, k)
    return f

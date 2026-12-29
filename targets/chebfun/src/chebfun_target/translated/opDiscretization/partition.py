"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/partition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def partition(disc: Any = _UNSET, values: Any = _UNSET) -> Any:
    u = ml.ml_empty()
    m = ml.ml_empty()
    isFun = ml.ml_dispatch('isFunVariable', ml.ml_getfield(disc, 'source'))
    m = ml.ones(ml.size(isFun))
    m = ml.ml_set_cow(m, ml.sum(ml.ml_getfield(disc, 'dimension')), isFun)
    u = ml.mat2cell(values, m, ml.size(values, 2))
    return u

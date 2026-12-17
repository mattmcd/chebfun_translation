"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/nargin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def nargin(N: Any = _UNSET) -> Any:
    nIn = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'op')))):
        nIn = ml.nargin(ml.ml_getfield(N, 'op'))
    else:
        nIn = 0
    return nIn

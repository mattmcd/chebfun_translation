"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/truncCoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def truncCoeffs(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    c = ml.ml_dispatch('truncCoeffs', ml.ml_getfield(f, 'onefun'), N)
    return c

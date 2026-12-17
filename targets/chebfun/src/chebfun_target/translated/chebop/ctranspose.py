"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/ctranspose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ctranspose(N: Any = _UNSET) -> Any:
    Nstar = ml.ml_empty()
    Nstar = ml.ml_dispatch('adjoint', N)
    return Nstar

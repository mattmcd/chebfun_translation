"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/round.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def round(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    arbitraryPoint = 0.1273881594
    fx = ml.feval(f, ml.ml_vertcat(ml.ml_neg(1), arbitraryPoint, 1))
    meanfx = ml.mean(fx, 1)
    f = ml.ml_setfield(f, 'coeffs', ml.round(meanfx))
    return f

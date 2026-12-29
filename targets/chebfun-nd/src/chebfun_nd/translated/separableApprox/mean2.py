"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/mean2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean2(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return v
    v = ml.ml_mrdivide(ml.ml_dispatch('sum2', f), ml.ml_dispatch('domainarea', f))
    return v

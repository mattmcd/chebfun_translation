"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/inner.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def inner(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'functionPoints', disc)
    x = _out_0
    w = _out_1
    F = ml.ml_times(w, ml.ml_get(f, ml.ml_transpose(x)))
    return F

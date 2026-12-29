"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/myind2sub.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def myind2sub(siz: Any = _UNSET, ndx: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        row = ml.ml_empty()
        col = ml.ml_empty()
        vi = ml.ml_add(ml.rem(ml.ml_sub(ndx, 1), ml.ml_get(siz, 1)), 1)
        col = ml.ml_add(ml.ml_mrdivide(ml.ml_sub(ndx, vi), ml.ml_get(siz, 1)), 1)
        row = ml.ml_add(ml.ml_sub(vi, 1), 1)
        return ml.ml_return_n(_nargout, row, col)

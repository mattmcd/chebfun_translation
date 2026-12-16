"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        maxVal = ml.ml_empty()
        maxPos = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
        maxVal = _out_0
        maxPos = _out_1
        maxVal = ml.ml_get(maxVal, 2, ml.ML_COLON)
        maxPos = ml.ml_get(maxPos, 2, ml.ML_COLON)
        return ml.ml_return_n(_nargout, maxVal, maxPos)

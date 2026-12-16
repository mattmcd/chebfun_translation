"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def min(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        minVal = ml.ml_empty()
        minPos = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
        minVal = _out_0
        minPos = _out_1
        minVal = ml.ml_get(minVal, 1, ml.ML_COLON)
        minPos = ml.ml_get(minPos, 1, ml.ML_COLON)
        return ml.ml_return_n(_nargout, minVal, minPos)

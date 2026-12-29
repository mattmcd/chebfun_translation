"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/max3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max3(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        val = ml.ml_empty()
        pos = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            val = ml.ml_empty()
            pos = ml.ml_empty()
            return ml.ml_return_n(_nargout, val, pos)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax3', f)
        val = _out_0
        pos = _out_1
        val = ml.ml_get(val, 2)
        pos = ml.ml_get(pos, 2, ml.ML_COLON)
        return ml.ml_return_n(_nargout, val, pos)

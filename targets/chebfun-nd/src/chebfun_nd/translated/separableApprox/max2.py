"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/max2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max2(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Y = ml.ml_empty()
        X = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            return ml.ml_return_n(_nargout, Y, X)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax2', f)
        Y = _out_0
        X = _out_1
        Y = ml.ml_get(Y, 2)
        X = ml.ml_get(X, 2, ml.ML_COLON)
        return ml.ml_return_n(_nargout, Y, X)

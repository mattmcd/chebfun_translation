"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/plateauCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plateauCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'classicCheck', f, values, data, pref)
        ishappy = _out_0
        cutoff = _out_1
        return ml.ml_return_n(_nargout, ishappy, cutoff)

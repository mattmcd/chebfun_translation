"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, ml.ml_getfield(f, 'onefun'))
        vals = _out_0
        onefunPos = _out_1
        pos = ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'For', False), onefunPos)
        return ml.ml_return_n(_nargout, vals, pos)

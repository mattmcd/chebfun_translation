"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        if ml.ml_bool(ml.isempty(g)):
            out = ml.true
        else:
            out = ml.false
        return out
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', g)
    gCore = _out_0
    gCols = _out_1
    gRows = _out_2
    gTubes = _out_3
    out = ml.ml_and(ml.ml_and(ml.ml_and(ml.isequal(fCore, gCore), ml.isequal(fCols, gCols)), ml.isequal(fRows, gRows)), ml.isequal(fTubes, gTubes))
    return out

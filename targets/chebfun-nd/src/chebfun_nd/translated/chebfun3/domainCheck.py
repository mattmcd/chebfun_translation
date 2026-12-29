"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/domainCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domainCheck(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) and ml.ml_bool(ml.isempty(g)))):
        out = ml.true
        return out
    elif ml.ml_bool(ml.xor(ml.isempty(f), ml.isempty(g))):
        out = ml.false
        return out
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    ignore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', g)
    ignore = _out_0
    gCols = _out_1
    gRows = _out_2
    gTubes = _out_3
    out = ml.ml_and(ml.ml_and(ml.ml_dispatch('domainCheck', fCols, gCols), ml.ml_dispatch('domainCheck', fRows, gRows)), ml.ml_dispatch('domainCheck', fTubes, gTubes))
    return out

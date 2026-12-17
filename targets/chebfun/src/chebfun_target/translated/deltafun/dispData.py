"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/dispData.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dispData(f: Any = _UNSET) -> Any:
    data = ml.ml_empty()
    deltaData = ml.ml_empty()
    data = ml.ml_dispatch('dispData', ml.ml_getfield(f, 'funPart'))
    if ml.ml_bool(ml.ml_dispatch('anyDelta', f)):
        deltaData = ml.ml_setfield(deltaData, 'name', 'deltas')
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(deltaData, 'data'), 'deltaMag', ml.ml_getfield(f, 'deltaMag'))
        deltaData = ml.ml_setfield(deltaData, 'data', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(deltaData, 'data'), 'deltaLoc', ml.ml_getfield(f, 'deltaLoc'))
        deltaData = ml.ml_setfield(deltaData, 'data', _nested_tmp)
        data = ml.ml_horzcat(data, ml.ml_cell((deltaData,)))
    return data

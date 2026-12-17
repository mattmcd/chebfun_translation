"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, ml.fieldnames(f)):
        out = ml.ml_getfield(f, str(prop))
    elif ml.ml_switch_match(_switch_val, 'deltas'):
        out = ml.ml_vertcat(ml.ml_getfield(f, 'deltaLoc'), ml.ml_getfield(f, 'deltaMag'))
    else:
        out = ml.get(ml.ml_getfield(f, 'funPart'), prop)
    return out

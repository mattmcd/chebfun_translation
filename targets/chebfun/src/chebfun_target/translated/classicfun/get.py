"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, 'domain'):
        out = ml.ml_getfield(f, 'domain')
    elif ml.ml_switch_match(_switch_val, 'onefun'):
        out = ml.ml_getfield(f, 'onefun')
    elif ml.ml_switch_match(_switch_val, 'mapping'):
        out = ml.ml_getfield(f, 'mapping')
    elif ml.ml_switch_match(_switch_val, 'exponents'):
        if ml.ml_bool(ml.ml_dispatch('issing', f)):
            out = ml.get(ml.ml_getfield(f, 'onefun'), prop)
        else:
            out = ml.ml_horzcat(0, 0)
    elif ml.ml_switch_match(_switch_val, 'deltas'):
        out = ml.ml_empty()
    elif ml.ml_switch_match(_switch_val, 'points'):
        out = ml.get(ml.ml_getfield(f, 'onefun'), prop)
        out = ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'For', False), out)
    else:
        out = ml.get(ml.ml_getfield(f, 'onefun'), prop)
    return out

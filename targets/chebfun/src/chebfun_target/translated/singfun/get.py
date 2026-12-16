"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, 'values'):
        pts = ml.get(ml.ml_getfield(f, 'smoothPart'), 'points')
        out = ml.feval(f, pts)
    elif ml.ml_switch_match(_switch_val, 'lval'):
        out = ml.feval(f, ml.ml_neg(1))
    elif ml.ml_switch_match(_switch_val, 'rval'):
        out = ml.feval(f, 1)
    elif ml.ml_switch_match(_switch_val, 'smoothPart'):
        out = ml.ml_getfield(f, 'smoothPart')
    elif ml.ml_switch_match(_switch_val, 'exponents'):
        out = ml.ml_getfield(f, 'exponents')
    else:
        out = ml.get(ml.ml_getfield(f, 'smoothPart'), prop)
    return out

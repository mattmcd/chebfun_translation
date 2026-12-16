"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, 'coeffs'):
        out = ml.ml_getfield(f, 'coeffs')
    elif ml.ml_switch_match(_switch_val, 'hscale'):
        out = ml.ml_getfield(f, 'hscale')
    elif ml.ml_switch_match(_switch_val, 'ishappy'):
        out = ml.ml_getfield(f, 'ishappy')
    elif ml.ml_switch_match(_switch_val, 'epslevel'):
        out = ml.ml_getfield(f, 'epslevel')
    elif ml.ml_switch_match(_switch_val, 'points'):
        out = f.points()
    elif ml.ml_switch_match(_switch_val, 'lval'):
        out = ml.ml_dispatch('lval', f)
    elif ml.ml_switch_match(_switch_val, 'rval'):
        out = ml.ml_dispatch('rval', f)
    elif ml.ml_switch_match(_switch_val, 'values'):
        out = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
    elif ml.ml_switch_match(_switch_val, 'vscale'):
        out = ml.ml_dispatch('vscale', f)
    elif ml.ml_switch_match(_switch_val, 'tech'):
        out = chebtech2
    else:
        ml.error('CHEBFUN:CHEBTECH2:get:propName', "Unknown property name '%s' for object of type CHEBTECH2.", prop)
    return out

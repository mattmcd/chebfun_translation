"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, ml.fieldnames(f)):
        out = ml.ml_getfield(f, str(prop))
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
        out = chebtech1
    else:
        ml.error('CHEBFUN:CHEBTECH1:get:propName', "Unknown property name '%s' for object of type CHEBTECH1.", prop)
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    _switch_val = prop
    if ml.ml_switch_match(_switch_val, ml.fieldnames(f)):
        out = ml.ml_getfield(f, str(prop))
    elif ml.ml_switch_match(_switch_val, 'vscale'):
        out = ml.ml_dispatch('vscale', f)
    elif ml.ml_switch_match(_switch_val, 'points'):
        out = f.points()
    elif ml.ml_switch_match(_switch_val, 'lval'):
        out = ml.feval(f, ml.ml_neg(1))
    elif ml.ml_switch_match(_switch_val, 'rval'):
        out = ml.feval(f, 1)
    elif ml.ml_switch_match(_switch_val, 'tech'):
        out = trigtech
    else:
        ml.error('CHEBFUN:TRIGTECH:GET:proname', "Unknown property name '%s' for object of type trigtech.", prop)
    return out

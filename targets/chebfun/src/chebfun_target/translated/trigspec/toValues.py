"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/toValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toValues(disc: Any = _UNSET, f: Any = _UNSET, flag: Any = _UNSET) -> Any:
    fx = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(f)):
        fx = f
        return fx
    dim = ml.ml_getfield(disc, 'dimension')
    tech = disc.returnTech()
    tech = tech()
    xx = trigpts(dim, ml.ml_getfield(f, 'domain'))
    fx = tech.vals2coeffs(ml.ml_get(f, xx))
    return fx

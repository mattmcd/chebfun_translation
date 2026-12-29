"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/findSingExponents.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def findSingExponents(op: Any = _UNSET, singType: Any = _UNSET) -> Any:
    exponents = ml.ml_empty()
    exponents = ml.zeros(1, 2)
    if ml.ml_bool(ml.isnumeric(op)):
        return exponents
    singEnd = ml.ml_cell(('left', 'right'))
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(singType, k), 'pole')):
            exponents = ml.ml_set_cow(exponents, singfun.findPoleOrder(op, ml.ml_cell_get(singEnd, k)), k)
        elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(singType, k), ml.ml_cell(('sing', 'root'))))):
            exponents = ml.ml_set_cow(exponents, singfun.findSingOrder(op, ml.ml_cell_get(singEnd, k)), k)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(singType, k), 'none')):
            exponents = ml.ml_set_cow(exponents, 0, k)
        else:
            ml.error('CHEBFUN:SINGFUN:findSingExponents:unknownPref', 'singType "%s" unknown.', ml.ml_cell_get(singType, k))
    return exponents

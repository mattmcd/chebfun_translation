"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/replaceBoundaryRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def replaceBoundaryRoots(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    newExps = ml.ml_empty()
    exps = ml.get(f, 'exponents')
    ind = ml.ml_ge(exps, 1)
    if ml.ml_bool(ml.ml_not(ml.any(ind))):
        return f
    newExps = exps
    newExps = ml.ml_set_cow(newExps, ml.ml_sub(ml.ml_get(exps, ind), ml.floor(ml.ml_get(exps, ind))), ind)
    pow = ml.ml_sub(exps, newExps)
    mult = singfun.constructSmoothPart((lambda pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(x, 1), ml.ml_get(pow, 1)), ml.ml_power(ml.ml_sub(1, x), ml.ml_get(pow, 2)))))(), ml.ml_empty(), ml.ml_empty())
    f = ml.ml_setfield(f, 'smoothPart', ml.ml_times(ml.ml_getfield(f, 'smoothPart'), mult))
    f = ml.ml_setfield(f, 'exponents', newExps)
    return f

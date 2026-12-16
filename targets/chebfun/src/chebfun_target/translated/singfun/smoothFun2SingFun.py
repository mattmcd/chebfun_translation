"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/smoothFun2SingFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def smoothFun2SingFun(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isa(f, 'singfun')):
        return f
    if ml.ml_bool(ml.isa(f, 'smoothfun')):
        g = f
        f = singfun.zeroSingFun()
        f = ml.ml_setfield(f, 'smoothPart', g)
    else:
        ml.error('CHEBFUN:SINGFUN:smoothFun2SingFun:unknownType', 'Unknown type of function passed.')
    return f

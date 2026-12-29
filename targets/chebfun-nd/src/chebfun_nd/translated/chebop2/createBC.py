"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/createBC.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def createBC(bcArg: Any = _UNSET, ends: Any = _UNSET) -> Any:
    bc = ml.ml_empty()
    if ml.ml_bool(ml.isa(bcArg, 'function_handle')):
        if ml.ml_bool(ml.ml_le(ml.nargin(bcArg), 1)):
            bc = chebfun(bcArg, ends)
        elif ml.ml_bool(ml.ml_eq(ml.nargin(bcArg), 2)):
            bc = bcArg
    elif ml.ml_bool(ml.isa(bcArg, 'double')):
        bc = chebfun(bcArg, ends)
    elif ml.ml_bool(ml.isa(bcArg, 'chebfun')):
        bc = bcArg
    elif ml.ml_bool(ml.isa(bcArg, 'char')):
        if ml.ml_bool(ml.strcmpi(bcArg, 'periodic')):
            bc = 'periodic'
        else:
            ml.error('CHEBFUN:CHEBOP2:createBC:word', 'Unrecognised boundary condition string.')
    else:
        ml.error('CHEBFUN:CHEBOP2:createBC:type', 'Unrecognised boundary condition syntax.')
    return bc

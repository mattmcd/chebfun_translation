"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/volt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def volt(kernel: Any = _UNSET, disc: Any = _UNSET, oneVar: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (kernel, disc, oneVar) if _a is not _UNSET])
    if disc is not _UNSET:
        disc = ml.ml_copy(disc)
    V = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        oneVar = ml.false
    x = ml.ml_dispatch('functionPoints', disc)
    n = ml.ml_getfield(disc, 'dimension')
    if ml.ml_bool(oneVar):
        V = ml.ml_get(kernel, x)
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ndgrid, x)
        X = _out_0
        Y = _out_1
        V = ml.ml_get(kernel, X, Y)
    disc = ml.ml_setfield(disc, 'source', operatorBlock.cumsum(ml.ml_getfield(disc, 'domain')))
    V = ml.ml_times(V, ml.ml_dispatch('matrix', disc, n))
    return V

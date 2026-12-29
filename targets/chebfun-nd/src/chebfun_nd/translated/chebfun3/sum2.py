"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum2(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dims) if _a is not _UNSET])
    ff = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        ff = ml.ml_empty()
        return ff
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dims = ml.ml_horzcat(1, 2)
    dim1 = ml.ml_get(dims, 1)
    dim2 = ml.ml_get(dims, 2)
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 2)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        core = ml.squeeze(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.sum(ml.ml_getfield(f, 'cols')), 1), ml.sum(ml.ml_getfield(f, 'rows')), 2))
        ff = ml.ml_mtimes(ml.ml_getfield(f, 'tubes'), core)
        ff = ml.ml_dispatch('simplify', ff)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        core = ml.ml_transpose(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.sum(ml.ml_getfield(f, 'cols')), 1), ml.sum(ml.ml_getfield(f, 'tubes')), 3))
        ff = ml.ml_mtimes(ml.ml_getfield(f, 'rows'), core)
        ff = ml.ml_dispatch('simplify', ff)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 2)))))):
        core = chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.sum(ml.ml_getfield(f, 'rows')), 2), ml.sum(ml.ml_getfield(f, 'tubes')), 3)
        ff = ml.ml_mtimes(ml.ml_getfield(f, 'cols'), core)
        ff = ml.ml_dispatch('simplify', ff)
    else:
        ml.error('CHEBFUN:CHEBFUN3:sum2:dims', 'dims must be a row vector containing two of 1, 2, and 3.')
    return ff

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinoperator/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(S: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (S,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    u = ml.ml_empty()
    L = ml.ml_getfield(S, 'lin')
    N = ml.ml_getfield(S, 'nonlin')
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        u = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(u, 'chebfun')) or ml.ml_bool(ml.isa(u, 'chebfun2')))) or ml.ml_bool(ml.isa(u, 'chebfun3')))):
            out = ml.ml_add(ml.ml_get(L, u), ml.ml_get(N, u))
        elif ml.ml_bool(ml.isa(u, 'chebmatrix')):
            u = ml.ml_transpose(ml.ml_getfield(u, 'blocks'))
            out = ml.ml_add(ml.ml_get(L, ml.ml_cell_get(u, ml.ML_COLON)), ml.ml_get(N, ml.ml_cell_get(u, ml.ML_COLON)))
    else:
        out = ml.ml_add(ml.ml_get(L, ml.ml_cell_get(varargin, ml.ML_COLON)), ml.ml_get(N, ml.ml_cell_get(varargin, ml.ML_COLON)))
    if ml.ml_bool((ml.ml_bool(ml.isa(out, 'chebfun2v')) or ml.ml_bool(ml.isa(out, 'chebfun3v')))):
        u = chebmatrix(ml.ml_get(out, 1))
        for k in ml.ml_iter(ml.ml_colon(2, ml.size(out, 1))):
            u = ml.ml_set_cow(u, ml.ml_get(out, k), k, 1)
        out = u
    return out

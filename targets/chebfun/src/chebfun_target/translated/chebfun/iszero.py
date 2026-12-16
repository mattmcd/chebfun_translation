"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        out = ml.true
        return out
    out = ml.cell(1, ml.numel(F))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        out = ml.ml_cell_set(out, columnIszero(ml.ml_get(F, k), *(varargin[0] if varargin else ())), k)
    out = ml.cell2mat(out)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
        out = ml.ml_transpose(out)
    return out

def columnIszero(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        tol = ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)
    out = ml.all(ml.ml_le(ml.ml_getfield(f, 'pointValues'), tol))
    k = 0
    while ml.ml_bool((ml.ml_bool(ml.ml_lt(k, ml.numel(ml.ml_getfield(f, 'funs')))) and ml.ml_bool(ml.any(out)))):
        k = ml.ml_add(k, 1)
        out = ml.ml_and(out, ml.ml_dispatch('iszero', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)))
    return out

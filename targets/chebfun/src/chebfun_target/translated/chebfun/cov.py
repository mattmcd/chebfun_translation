"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cov.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cov(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, g) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.NaN
        return out
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(f), ml.size(g))))))):
        ml.error('CHEBFUN:CHEBFUN:cov:size', ' CHEBFUN dimensions do not agree.')
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        ml.error('CHEBFUN:CHEBFUN:cov:nargin', 'CHEBFUN/COV does not support normalization.')
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            out = ml.ml_transpose(ml.ml_dispatch('cov', ml.ml_transpose(f)))
        else:
            out = ml.ml_transpose(ml.ml_dispatch('cov', ml.ml_transpose(f), ml.ml_transpose(g)))
        return out
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', f), 1)):
            out = ml.var(f)
            return out
        else:
            Y = ml.ml_sub(f, ml.mean(f))
            out = ml.diag(ml.mean(ml.ml_times(Y, ml.conj(Y))))
            Y = ml.mat2cell(Y)
            for j in ml.ml_iter(ml.ml_colon(1, ml.numel(Y))):
                for k in ml.ml_iter(ml.ml_colon(ml.ml_add(j, 1), ml.numel(Y))):
                    out = ml.ml_set_cow(out, ml.mean(ml.ml_times(ml.ml_cell_get(Y, j), ml.conj(ml.ml_cell_get(Y, k)))), j, k)
                    out = ml.ml_set_cow(out, ml.conj(ml.ml_get(out, j, k)), k, j)
    else:
        Y = ml.ml_dispatch('cheb2cell', ml.ml_sub(f, ml.mean(f)))
        Z = ml.ml_dispatch('cheb2cell', ml.ml_sub(g, ml.mean(g)))
        out = ml.zeros(ml.numel(f))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(Y))):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(Y))):
                out = ml.ml_set_cow(out, ml.mean(ml.ml_times(ml.ml_cell_get(Y, j), ml.conj(ml.ml_cell_get(Z, k)))), j, k)
    return out

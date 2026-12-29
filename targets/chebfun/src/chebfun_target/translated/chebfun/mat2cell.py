"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2cell(F: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, M, N) if _a is not _UNSET])
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        G = ml.ml_cell((F,))
        return G
    numCols = ml.ml_dispatch('numColumns', F)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
            M = ml.ones(1, numCols)
            N = 1
        else:
            M = 1
            N = ml.ones(1, numCols)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
            N = 1
        else:
            N = M
            M = 1
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
        G = ml.ml_transpose(ml.mat2cell(ml.ml_transpose(F), N, M))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(G))):
            G = ml.ml_cell_set(G, ml.ml_transpose(ml.ml_cell_get(G, k)), k)
        return G
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(M))) or ml.ml_bool(ml.ml_ne(M, 1)))) or ml.ml_bool(ml.ml_ne(ml.sum(N), numCols)))):
        ml.error('CHEBFUN:CHEBFUN:mat2cell:size', ml.ml_horzcat('Input arguments, M and N, must sum to each dimension of the', ' input size, [1,%d].'), numCols)
    if ml.ml_bool(ml.ml_gt(ml.numel(F), 1)):
        G = quasiMat2cell(F, M, N)
    else:
        G = columnMat2cell(F, M, N)
    return G

def columnMat2cell(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    cellFuns = ml.ml_empty()
    numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    cellFuns = ml.cell(numFuns, ml.numel(N))
    for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
        cellFuns = ml.ml_set_cow(cellFuns, ml.mat2cell(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), M, N), k, ml.ML_COLON)
    index = ml.mat2cell(ml.ml_colon(1, ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2)), M, N)
    for k in ml.ml_iter(ml.ml_colon(ml.numel(N), 1, ml.ml_neg(1))):
        g = ml.ml_cell_set(g, chebfun(ml.ml_transpose(ml.ml_get(cellFuns, ml.ML_COLON, k))), k)
        _nested_tmp = ml.ml_setfield(ml.ml_cell_get(g, k), 'pointValues', ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON, ml.ml_cell_get(index, k)))
        g = ml.ml_cell_set(g, _nested_tmp, k)
    return g

def quasiMat2cell(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    idx = ml.mat2cell(ml.ml_colon(1, ml.numel(f)), M, N)
    for k in ml.ml_iter(ml.ml_colon(ml.numel(idx), 1, ml.ml_neg(1))):
        g = ml.ml_cell_set(g, ml.ml_get(f, ml.ml_cell_get(idx, k)), k)
    return g

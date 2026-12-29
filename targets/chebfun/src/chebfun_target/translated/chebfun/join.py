"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/join.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def join(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        f = chebfun()
        return f
    elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
        f = ml.ml_cell_get(varargin, 1)
        return f
    numCols = ml.cellfun((lambda *_a: ml.ml_dispatch('numColumns', *_a)), varargin)
    numEls = ml.cellfun(ml.numel, varargin)
    if ml.ml_bool(ml.any(ml.ml_gt(numCols, 1))):
        args = ml.cellfun((lambda *_a: ml.ml_dispatch('cheb2cell', *_a)), varargin, 'UniformOut', ml.false)
        try:
            args = ml.reshape(ml.ml_array(ml.ml_cell_get(args, ml.ML_COLON)), ml.max(ml.size(ml.ml_cell_get(args, 1))), _nargin)
        except Exception:
            ml.error('CHEBFUN:CHEBFUN:join:dim', 'Matrix dimensions must agree.')
        for k in ml.ml_iter(ml.ml_colon(ml.ml_get(numCols, 1), 1, ml.ml_neg(1))):
            f = ml.ml_set_cow(f, columnJoin(*ml.ml_as_csl(ml.ml_cell_get(args, k, ml.ML_COLON))), k)
        if ml.ml_bool(ml.all(ml.ml_eq(numEls, 1))):
            f = ml.ml_dispatch('quasi2cheb', f)
    else:
        f = columnJoin(*(varargin[0] if varargin else ()))
    return f

def columnJoin(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    funs = ml.ml_empty()
    newDom = ml.ml_empty()
    transStates = ml.cell2mat(ml.ml_transpose(ml.cellfun((lambda f: ml.logical(ml.ml_getfield(f, 'isTransposed'))), varargin, 'UniformOutput', ml.false)))
    if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.all(transStates)) or ml.ml_bool(ml.all(ml.ml_not(transStates)))))):
        ml.error('CHEBFUN:CHEBFUN:join:columnJoin:trans', 'All inputs to JOIN must have the same transposition state.')
    transState = ml.ml_get(transStates, 1)
    funs = ml.cellfun((lambda f: ml.ml_getfield(f, 'funs')), varargin, 'UniformOutput', ml.false)
    funs = ml.ml_array(ml.ml_cell_get(funs, ml.ML_COLON))
    oldDom = ml.cell2mat(ml.ml_transpose(ml.cellfun((lambda f: ml.ml_getfield(f, 'domain')), funs, 'UniformOutput', ml.false)))
    lengths = ml.diff(oldDom, ml.ml_empty(), 2)
    newDom = oldDom
    for k in ml.ml_iter(ml.ml_colon(2, ml.numel(funs))):
        newDom = ml.ml_set_cow(newDom, ml.ml_add(ml.ml_get(newDom, ml.ml_sub(k, 1), 2), ml.ml_horzcat(0, ml.ml_get(lengths, k))), k, ml.ML_COLON)
        funs = ml.ml_cell_set(funs, ml.ml_dispatch('changeMap', ml.ml_cell_get(funs, k), ml.ml_get(newDom, k, ml.ML_COLON)), k)
    f = chebfun(funs)
    f = ml.ml_setfield(f, 'isTransposed', transState)
    return f

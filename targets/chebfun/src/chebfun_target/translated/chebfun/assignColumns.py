"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def assignColumns(f: Any = _UNSET, colIdx: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))):
        ml.error('CHEBFUN:CHEBFUN:assignColumns:notChebfun', 'First input must be a CHEBFUN.')
    numColsF = ml.ml_dispatch('numColumns', f)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(colIdx))) and ml.ml_bool(ml.strcmp(colIdx, ':')))):
        colIdx = ml.ml_colon(1, numColsF)
    if ml.ml_bool(ml.isempty(g)):
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            f = ml.ml_set_cow(f, ml.ml_empty(), colIdx)
        else:
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('assignColumns', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), colIdx, ml.ml_empty()), k)
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'pointValues'), ml.ml_empty(), ml.ML_COLON, colIdx)
            f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
        if ml.ml_bool(ml.ml_eq(ml.numel(f), 0)):
            f = chebfun()
        return f
    if ml.ml_bool(ml.isnumeric(g)):
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
            g = ml.ml_transpose(g)
            g = ml.ml_transpose(chebfun(g, domain(f, 'ends')))
        else:
            g = chebfun(g, domain(f, 'ends'))
    if ml.ml_bool((ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'), ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed'))) or ml.ml_bool(ml.ml_ne(ml.numel(colIdx), ml.ml_dispatch('numColumns', g))))):
        ml.error('CHEBFUN:CHEBFUN:assignColumns:numCols', 'Subscripted assignment dimension mismatch.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(colIdx), numColsF)) and ml.ml_bool(ml.isequal(colIdx, ml.ml_colon(1, numColsF))))):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN:assignColumns:domain', 'Inconsistent domains; domain(f) ~= domain(g).')
        f = g
        return f
    if ml.ml_bool(ml.ml_gt(ml.max(colIdx), numColsF)):
        if ml.ml_bool(ml.isempty(f)):
            dom = ml.ml_getfield(g, 'domain')
        else:
            dom = ml.ml_getfield(f, 'domain')
        z = chebfun(ml.zeros(1, ml.ml_sub(ml.max(colIdx), numColsF)), dom)
        f = ml.ml_horzcat(f, z)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
        f = _out_0
        g = _out_1
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('assignColumns', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), colIdx, ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'pointValues'), ml.ml_getfield(g, 'pointValues'), ml.ML_COLON, colIdx, ml.ML_COLON)
        f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    else:
        f = ml.ml_dispatch('cheb2quasi', f)
        g = ml.ml_dispatch('cheb2cell', g)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(colIdx))):
            f = ml.ml_set_cow(f, ml.ml_cell_get(g, k), ml.ml_get(colIdx, k))
    return f

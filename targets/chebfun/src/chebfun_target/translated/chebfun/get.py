"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, prop: Any = _UNSET, simpLevel: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, prop, simpLevel) if _a is not _UNSET])
    out = ml.ml_empty()
    colDeltaData = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        simpLevel = 2
    _switch_val = prop
    if ml.ml_bool(ml.ml_eq(_switch_val, 'domain')) or ml.ml_bool(ml.ml_eq(_switch_val, 'ends')):
        out = domain(f)
    elif ml.ml_switch_match(_switch_val, 'vscale'):
        out = ml.ml_dispatch('vscale', f)
    elif ml.ml_switch_match(_switch_val, 'hscale'):
        out = ml.ml_dispatch('hscale', f)
    elif ml.ml_switch_match(_switch_val, 'ishappy'):
        out = ml.ml_dispatch('ishappy', f)
    elif ml.ml_switch_match(_switch_val, ml.fieldnames(f)):
        out = ml.cell(1, ml.numel(f))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f), 1)):
            out = ml.ml_cell_set(out, ml.ml_getfield(ml.ml_get(f, k), str(prop)), k)
        if ml.ml_bool(ml.ml_eq(ml.numel(out), 1)):
            out = ml.ml_cell_get(out, 1)
    elif ml.ml_switch_match(_switch_val, 'lval'):
        dom = domain(f)
        out = ml.feval(f, ml.ml_get(dom, 1))
    elif ml.ml_switch_match(_switch_val, 'rval'):
        dom = domain(f)
        out = ml.feval(f, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    elif ml.ml_switch_match(_switch_val, 'lval-local'):
        out = getSimpleNumericLocalProp(f, 'lval', simpLevel)
    elif ml.ml_switch_match(_switch_val, 'rval-local'):
        out = getSimpleNumericLocalProp(f, 'rval', simpLevel)
    elif ml.ml_switch_match(_switch_val, 'vscale-local'):
        out = getSimpleNumericLocalProp(f, 'vscale', simpLevel)
    elif ml.ml_bool(ml.ml_eq(_switch_val, 'values')) or ml.ml_bool(ml.ml_eq(_switch_val, 'coeffs')) or ml.ml_bool(ml.ml_eq(_switch_val, 'points')):
        out = getSimpleNumericLocalProp(f, prop, simpLevel)
    elif ml.ml_bool(ml.ml_eq(_switch_val, 'exps')) or ml.ml_bool(ml.ml_eq(_switch_val, 'exponents')):
        out = getArbitraryLocalProp(f, 'exponents', simpLevel)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(simpLevel, 1)) and ml.ml_bool(ml.iscell(out)))) and ml.ml_bool(ml.ml_eq(ml.size(out, 2), 1)))):
            out = ml.cell2mat(out)
    elif ml.ml_switch_match(_switch_val, 'deltas'):
        out = getArbitraryLocalProp(f, 'deltas', 0)
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_dispatch('numColumns', f))):
            colDeltaData = ml.ml_transpose(ml.ml_cell_get(out, k))
            maxRows = ml.max(ml.cellfun((lambda A: ml.size(A, 1)), colDeltaData))
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(colDeltaData))):
                nRows = ml.size(ml.ml_cell_get(colDeltaData, j), 1)
                nCols = ml.size(ml.ml_cell_get(colDeltaData, j), 2)
                if ml.ml_bool(ml.ml_lt(nRows, maxRows)):
                    colDeltaData = ml.ml_cell_set(colDeltaData, ml.ml_vertcat(ml.ml_cell_get(colDeltaData, j), ml.zeros(ml.ml_sub(maxRows, nRows), nCols)), j)
            colDeltaData = ml.ml_horzcat(*ml.ml_cell_expand(colDeltaData))
            if ml.ml_bool(ml.ml_not(ml.isempty(colDeltaData))):
                _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeColumns, ml.ml_get(colDeltaData, ml.ml_colon(2, ml.ml_end(colDeltaData, 0, 2)), ml.ML_COLON), ml.ml_get(colDeltaData, 1, ml.ML_COLON))
                mag = _out_0
                loc = _out_1
                out = ml.ml_cell_set(out, ml.ml_vertcat(loc, mag), k)
            else:
                out = ml.ml_cell_set(out, ml.ml_empty(), k)
        if ml.ml_bool(ml.ml_eq(ml.numel(out), 1)):
            out = ml.ml_cell_get(out, 1)
    elif ml.ml_switch_match(_switch_val, 'deltas-local'):
        out = getArbitraryLocalProp(f, 'deltas', simpLevel)
    elif ml.ml_switch_match(_switch_val, 'imps'):
        ml.warning('CHEBFUN:CHEBFUN:get:imps', "'imps' property is deprecated.  Use 'deltas' instead.")
        out = ml.get(f, 'deltas')
    else:
        ml.error('CHEBFUN:CHEBFUN:get:badProp', "'%s' is not a recognized CHEBFUN property name.", prop)
    return out

def getSimpleNumericLocalProp(f: Any = _UNSET, prop: Any = _UNSET, simpLevel: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        out = getSimpleNumericLocalPropArrayValued(f, prop)
    else:
        out = getArbitraryLocalPropQuasimatrix(f, prop)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(simpLevel, 0)) and ml.ml_bool(canConvertCellOfCellsTo2DCellArray(out)))):
        out = ml.ml_horzcat(*ml.ml_cell_expand(out))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(simpLevel, 1)) and ml.ml_bool(canConvert2DCellArrayToNumeric(out)))):
            out = ml.cell2mat(out)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        out = ml.ml_transpose(out)
    return out

def getArbitraryLocalProp(f: Any = _UNSET, prop: Any = _UNSET, simpLevel: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)))):
        out = getArbitraryLocalProp(ml.ml_dispatch('cheb2quasi', f), prop)
        return out
    out = getArbitraryLocalPropQuasimatrix(f, prop)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(simpLevel, 0)) and ml.ml_bool(canConvertCellOfCellsTo2DCellArray(out)))):
        out = ml.ml_horzcat(*ml.ml_cell_expand(out))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(simpLevel, 1)) and ml.ml_bool(ml.ml_eq(ml.numel(out), 1)))):
            out = ml.ml_cell_get(out, 1)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        out = ml.ml_transpose(out)
    return out

def getSimpleNumericLocalPropArrayValued(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    tmp = ml.ml_empty()
    nCols = ml.ml_dispatch('numColumns', f)
    nFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    tmp = ml.cell(nFuns, nCols)
    for j in ml.ml_iter(ml.ml_colon(1, nFuns)):
        funPropVal = ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j), prop)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, funPropVal)
        funPropValRows = _out_0
        funPropValCols = _out_1
        if ml.ml_bool(ml.ml_eq(funPropValCols, 1)):
            funPropVal = ml.repmat(funPropVal, 1, nCols)
        elif ml.ml_bool(ml.ml_ne(funPropValCols, nCols)):
            ml.error('CHEBFUN:CHEBFUN:get:getSimpleNumericLocalPropArrayValued:notSimple', 'Property is not simple.')
        tmp = ml.ml_set_cow(tmp, ml.mat2cell(funPropVal, funPropValRows, ml.ones(nCols, 1)), j, ml.ML_COLON)
    out = ml.cell(1, nCols)
    for k in ml.ml_iter(ml.ml_colon(1, nCols)):
        out = ml.ml_cell_set(out, ml.ml_vertcat(ml.ml_get(tmp, ml.ML_COLON, k)), k)
    return out

def getArbitraryLocalPropQuasimatrix(f: Any = _UNSET, prop: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    nCols = ml.ml_dispatch('numColumns', f)
    out = ml.cell(1, nCols)
    for k in ml.ml_iter(ml.ml_colon(1, nCols)):
        nFuns = ml.numel(ml.ml_getfield(ml.ml_get(f, k), 'funs'))
        out = ml.ml_cell_set(out, ml.cell(nFuns, 1), k)
        for j in ml.ml_iter(ml.ml_colon(1, nFuns)):
            _nested_tmp = ml.ml_cell_set(ml.ml_cell_get(out, k), ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(f, k), 'funs', False), j), prop), j)
            out = ml.ml_cell_set(out, _nested_tmp, k)
    return out

def canConvertCellOfCellsTo2DCellArray(out: Any = _UNSET) -> Any:
    canConvert = ml.ml_empty()
    canConvert = ml.ml_not(ml.any(ml.diff(ml.cellfun((lambda C: ml.size(C, 1)), out))))
    return canConvert

def canConvert2DCellArrayToNumeric(out: Any = _UNSET) -> Any:
    canConvert = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, out)
    nFuns = _out_0
    nCols = _out_1
    if ml.ml_bool(ml.ml_gt(nFuns, 1)):
        nRowsNeeded = 1
    else:
        nRowsNeeded = ml.size(ml.ml_cell_get(out, 1), 1)
    for j in ml.ml_iter(ml.ml_colon(1, nFuns, 1)):
        for k in ml.ml_iter(ml.ml_colon(1, nCols, 1)):
            if ml.ml_bool(ml.ml_ne(ml.size(ml.ml_cell_get(out, j, k), 1), nRowsNeeded)):
                canConvert = ml.false
                return canConvert
    canConvert = ml.true
    return canConvert

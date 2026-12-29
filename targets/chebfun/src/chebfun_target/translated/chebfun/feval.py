"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(F: Any = _UNSET, x: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        out = ml.ml_empty()
        return out
    elif ml.ml_bool(ml.isempty(x)):
        out = ml.zeros(ml.size(x))
        return out
    if ml.ml_bool(ml.isa(F, 'function_handle')):
        out = ml.ml_get(F, x, ml.ml_cell_get(varargin, ml.ML_COLON))
        return out
    if ml.ml_bool(ml.isa(x, 'chebfun')):
        out = ml.compose(x, F)
        return out
    if ml.ml_bool(ml.ischar(x)):
        if ml.ml_bool(ml.any(ml.strcmpi(x, ml.ml_cell(('left', 'start', '-'))))):
            out = ml.ml_get(ml.ml_getfield(F, 'pointValues', False), 1, ml.ML_COLON)
        elif ml.ml_bool(ml.any(ml.strcmpi(x, ml.ml_cell(('right', 'end', '+'))))):
            out = ml.ml_get(ml.ml_getfield(F, 'pointValues', False), ml.ml_end(ml.ml_getfield(F, 'pointValues', False), 0, 2), ml.ML_COLON)
        else:
            ml.error('CHEBFUN:CHEBFUN:feval:strInput', 'Unknown input argument "%s".', x)
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
            out = ml.ml_transpose(out)
        return out
    if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
        out = columnFeval(F, x, *(varargin[0] if varargin else ()))
    else:
        out = ml.cell(1, ml.numel(F))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            out = ml.ml_cell_set(out, columnFeval(ml.ml_get(F, k), x, *(varargin[0] if varargin else ())), k)
        out = ml.cell2mat(out)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
        ndimsx = ml.ndims(x)
        if ml.ml_bool(ml.ml_le(ndimsx, 2)):
            out = ml.ml_transpose(out)
        else:
            out = ml.permute(out, ml.ml_horzcat(2, 1, ml.ml_colon(3, ndimsx)))
    return out

def columnFeval(f: Any = _UNSET, x: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, x) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    sizefx = ml.ml_empty()
    sizex = ml.size(x)
    ndimsx = ml.ndims(x)
    x = ml.ml_get(x, ml.ML_COLON)
    numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    funs = ml.ml_getfield(f, 'funs')
    dom = ml.ml_getfield(f, 'domain')
    isTrans = ml.ml_getfield(f, 'isTransposed')
    leftFlag = 0
    rightFlag = 0
    if ml.ml_bool(ml.ml_gt(_nargin, 2)):
        lr = ml.ml_cell_get(varargin, 1)
        leftFlag = ml.any(ml.strcmpi(lr, ml.ml_cell(('left', '-'))))
        rightFlag = ml.any(ml.strcmpi(lr, ml.ml_cell(('right', '+'))))
        if ml.ml_bool(ml.ml_not((ml.ml_bool(leftFlag) or ml.ml_bool(rightFlag)))):
            if ml.ml_bool(ml.ischar(lr)):
                ml.error('CHEBFUN:CHEBFUN:feval:leftRightChar', 'Unknown input argument "%s".', lr)
            else:
                ml.error('CHEBFUN:CHEBFUN:feval:leftRight', 'Unknown input argument.')
    if ml.ml_bool(ml.ml_eq(numFuns, 1)):
        out = ml.feval(ml.ml_cell_get(funs, 1), ml.ml_get(x, ml.ML_COLON), *(varargin[0] if varargin else ()))
        numCols = ml.size(out, 2)
    else:
        numCols = ml.ml_dispatch('numColumns', f)
        out = ml.zeros(ml.numel(x), numCols)
        domInf = ml.ml_horzcat(ml.ml_neg(ml.inf), ml.ml_get(dom, ml.ml_colon(2, ml.ml_sub(ml.ml_end(dom, 0, 1), 1))), ml.inf)
        xReal = ml.real(x)
        for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
            I = ml.ml_and(ml.ml_ge(xReal, ml.ml_get(domInf, k)), ml.ml_lt(xReal, ml.ml_get(domInf, ml.ml_add(k, 1))))
            if ml.ml_bool(ml.any(ml.ml_get(I, ml.ML_COLON))):
                out = ml.ml_set_cow(out, ml.feval(ml.ml_cell_get(funs, k), ml.ml_get(x, I), *(varargin[0] if varargin else ())), I, ml.ML_COLON)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, x, dom)
    xAtBreaks = _out_0
    domIndices = _out_1
    if ml.ml_bool(ml.any(xAtBreaks)):
        if ml.ml_bool(leftFlag):
            rvals = ml.get(f, 'rval-local')
            if ml.ml_bool(isTrans):
                rvals = ml.ml_transpose(rvals)
            pointValues = ml.ml_vertcat(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), 1, ml.ML_COLON), rvals)
        elif ml.ml_bool(rightFlag):
            lvals = ml.get(f, 'lval-local')
            if ml.ml_bool(isTrans):
                lvals = ml.ml_transpose(lvals)
            pointValues = ml.ml_vertcat(lvals, ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ml_end(ml.ml_getfield(f, 'pointValues', False), 0, 2), ml.ML_COLON))
        else:
            pointValues = ml.ml_getfield(f, 'pointValues')
        out = ml.ml_set_cow(out, ml.ml_get(pointValues, ml.ml_get(domIndices, xAtBreaks), ml.ML_COLON), xAtBreaks, ml.ML_COLON)
    sizefx = sizex
    sizefx = ml.ml_set_cow(sizefx, ml.ml_mtimes(numCols, ml.ml_get(sizex, 2)), 2)
    if ml.ml_bool(ml.ml_eq(ndimsx, 2)):
        out = ml.reshape(out, sizefx)
    else:
        blockLength = ml.ml_mtimes(ml.ml_get(sizex, 1), ml.ml_get(sizex, 2))
        blocksPerCol = ml.prod(ml.ml_get(sizex, ml.ml_colon(3, ml.ml_end(sizex, 0, 1))))
        out = ml.reshape(ml.cell2mat(ml.ml_transpose(ml.mat2cell(out, ml.ml_mtimes(blockLength, ml.ones(1, blocksPerCol)), ml.ones(1, numCols)))), sizefx)
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(g: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if g is not _UNSET:
        g = ml.ml_copy(g)
    PP = ml.ml_empty()
    colData = ml.ml_empty()
    colVals = ml.ml_empty()
    grid = ml.ml_empty()
    minSample = ml.ml_empty()
    prefx = ml.ml_empty()
    prefy = ml.ml_empty()
    rowData = ml.ml_empty()
    rowVals = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, parseInputs, op, *(varargin[0] if varargin else ()))
    op = _out_0
    dom = _out_1
    prefx = _out_2
    prefy = _out_3
    isEqui = _out_4
    isTrig = _out_5
    fixedRank = _out_6
    vectorize = _out_7
    techx = prefx.tech()
    techy = prefy.tech()
    tprefx = ml.ml_getfield(techx, 'techPref')
    tprefy = ml.ml_getfield(techy, 'techPref')
    minSample = ml.ml_horzcat(ml.ml_getfield(tprefx, 'minSamples'), ml.ml_getfield(tprefy, 'minSamples'))
    maxSample = ml.ml_horzcat(ml.ml_getfield(tprefx, 'maxLength'), ml.ml_getfield(tprefy, 'maxLength'))
    sampleTest = ml.ml_or(ml.ml_getfield(ml.ml_getfield(prefx, 'cheb2Prefs'), 'sampleTest'), ml.ml_getfield(ml.ml_getfield(prefy, 'cheb2Prefs'), 'sampleTest'))
    maxRank = ml.ml_horzcat(ml.ml_getfield(ml.ml_getfield(prefx, 'cheb2Prefs'), 'maxRank'), ml.ml_getfield(ml.ml_getfield(prefy, 'cheb2Prefs'), 'maxRank'))
    pseudoLevel = ml.min(ml.ml_getfield(ml.ml_getfield(prefx, 'cheb2Prefs'), 'chebfun2eps'), ml.ml_getfield(ml.ml_getfield(prefy, 'cheb2Prefs'), 'chebfun2eps'))
    minSample = ml.ml_set_cow(minSample, ml.ml_power(2, ml.floor(ml.log2(ml.ml_get(minSample, isTrig)))), isTrig)
    minSample = ml.ml_set_cow(minSample, ml.ml_add(ml.ml_power(2, ml.floor(ml.log2(ml.ml_sub(ml.ml_get(minSample, ml.ml_not(isTrig)), 1)))), 1), ml.ml_not(isTrig))
    factor = 4
    isHappy = 0
    failure = 0
    if ml.ml_bool(ml.isa(op, 'chebfun2')):
        g = fixTheRank(op, fixedRank)
        return g
    if ml.ml_bool((ml.ml_bool(ml.any(isEqui)) and ml.ml_bool(ml.ml_not(ml.isa(op, 'double'))))):
        ml.error('CHEBFUN:CHEBFUN2:constructor:equi', 'The EQUI flag is valid only when constructing from numeric data')
    if ml.ml_bool(ml.isa(op, 'double')):
        g = constructFromDouble(op, dom, prefx, prefy, isEqui, isTrig)
        g = fixTheRank(g, fixedRank)
        return g
    while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
        grid = minSample
        _out_0, _out_1 = ml.ml_call_nargout(2, points2D, ml.ml_get(grid, 1), ml.ml_get(grid, 2), dom, prefx, prefy)
        xx = _out_0
        yy = _out_1
        vals = evaluate(op, xx, yy, vectorize)
        vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
        if ml.ml_bool(ml.isinf(vscale)):
            ml.error('CHEBFUN:CHEBFUN2:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(vals, ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBFUN2:constructor:nan', 'Function returned NaN when evaluated')
        _out_0, _out_1 = ml.ml_call_nargout(2, getTol, xx, yy, vals, dom, pseudoLevel)
        relTol = _out_0
        absTol = _out_1
        prefx = ml.ml_setfield(prefx, 'chebfuneps', relTol)
        prefy = ml.ml_setfield(prefy, 'chebfuneps', relTol)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, completeACA, vals, absTol, factor)
        pivotVal = _out_0
        pivotPos = _out_1
        rowVals = _out_2
        colVals = _out_3
        iFail = _out_4
        strike = 1
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(iFail) and ml.ml_bool(ml.all(ml.ml_le(grid, ml.ml_add(ml.ml_mtimes(factor, ml.ml_sub(maxRank, 1)), 1)))))) and ml.ml_bool(ml.ml_lt(strike, 3)))):
            grid = ml.ml_set_cow(grid, gridRefine(ml.ml_get(grid, 1), prefx), 1)
            grid = ml.ml_set_cow(grid, gridRefine(ml.ml_get(grid, 2), prefy), 2)
            _out_0, _out_1 = ml.ml_call_nargout(2, points2D, ml.ml_get(grid, 1), ml.ml_get(grid, 2), dom, prefx, prefy)
            xx = _out_0
            yy = _out_1
            vals = evaluate(op, xx, yy, vectorize)
            vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol, xx, yy, vals, dom, pseudoLevel)
            relTol = _out_0
            absTol = _out_1
            prefx = ml.ml_setfield(prefx, 'chebfuneps', relTol)
            prefy = ml.ml_setfield(prefy, 'chebfuneps', relTol)
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, completeACA, vals, absTol, factor)
            pivotVal = _out_0
            pivotPos = _out_1
            rowVals = _out_2
            colVals = _out_3
            iFail = _out_4
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(pivotVal, 1)), ml.ml_mtimes(ml.ml_mtimes(1e4, vscale), relTol))):
                strike = ml.ml_add(strike, 1)
        if ml.ml_bool(ml.any(ml.ml_gt(grid, ml.ml_add(ml.ml_mtimes(factor, ml.ml_sub(maxRank, 1)), 1)))):
            ml.warning('CHEBFUN:CHEBFUN2:constructor:rank', 'Not a low-rank function.')
            failure = 1
        colData = ml.ml_setfield(colData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.inf))
        colData = ml.ml_setfield(colData, 'vscale', vscale)
        colTech = techy.make(ml.sum(colVals, 2), colData)
        resolvedCols = ml.ml_dispatch('happinessCheck', colTech, ml.ml_empty(), ml.sum(colVals, 2), colData, prefy)
        rowData = ml.ml_setfield(rowData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.inf))
        rowData = ml.ml_setfield(rowData, 'vscale', vscale)
        rowTech = techx.make(ml.sum(ml.ml_transpose(rowVals), 2), rowData)
        resolvedRows = ml.ml_dispatch('happinessCheck', rowTech, ml.ml_empty(), ml.sum(ml.ml_transpose(rowVals), 2), rowData, prefx)
        isHappy = ml.ml_and(resolvedRows, resolvedCols)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(pivotVal), 1)) and ml.ml_bool(ml.ml_eq(pivotVal, 0)))):
            pivPos = ml.ml_horzcat(0, 0)
            isHappy = 1
        else:
            pivPos = ml.ml_transpose(ml.ml_vertcat(ml.ml_get(xx, 1, ml.ml_get(pivotPos, ml.ML_COLON, 2)), ml.ml_transpose(ml.ml_get(yy, ml.ml_get(pivotPos, ml.ML_COLON, 1), 1))))
            PP = pivotPos
        n = ml.ml_get(grid, 2)
        m = ml.ml_get(grid, 1)
        while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
            if ml.ml_bool(ml.ml_not(resolvedCols)):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefine, n, prefy)
                n = _out_0
                nesting = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_get(pivPos, ml.ML_COLON, 1), myPoints(n, ml.ml_get(dom, ml.ml_colon(3, 4)), prefy))
                xx = _out_0
                yy = _out_1
                colVals = evaluate(op, xx, yy, vectorize)
                PP = ml.ml_set_cow(PP, ml.ml_get(nesting, ml.ml_get(PP, ml.ML_COLON, 1)), ml.ML_COLON, 1)
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_get(pivPos, ml.ML_COLON, 1), myPoints(n, ml.ml_get(dom, ml.ml_colon(3, 4)), prefy))
                xx = _out_0
                yy = _out_1
                colVals = evaluate(op, xx, yy, vectorize)
            if ml.ml_bool(ml.ml_not(resolvedRows)):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefine, m, prefx)
                m = _out_0
                nesting = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, myPoints(m, ml.ml_get(dom, ml.ml_colon(1, 2)), prefx), ml.ml_get(pivPos, ml.ML_COLON, 2))
                xx = _out_0
                yy = _out_1
                rowVals = evaluate(op, xx, yy, vectorize)
                PP = ml.ml_set_cow(PP, ml.ml_get(nesting, ml.ml_get(PP, ml.ML_COLON, 2)), ml.ML_COLON, 2)
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, myPoints(m, ml.ml_get(dom, ml.ml_colon(1, 2)), prefx), ml.ml_get(pivPos, ml.ML_COLON, 2))
                xx = _out_0
                yy = _out_1
                rowVals = evaluate(op, xx, yy, vectorize)
            nn = ml.numel(pivotVal)
            for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nn, 1))):
                colVals = ml.ml_set_cow(colVals, ml.ml_sub(ml.ml_get(colVals, ml.ML_COLON, ml.ml_colon(ml.ml_add(kk, 1), ml.ml_end(colVals, 1, 2))), ml.ml_mtimes(ml.ml_get(colVals, ml.ML_COLON, kk), ml.ml_rdivide(ml.ml_get(rowVals, kk, ml.ml_get(PP, ml.ml_colon(ml.ml_add(kk, 1), nn), 2)), ml.ml_get(pivotVal, kk)))), ml.ML_COLON, ml.ml_colon(ml.ml_add(kk, 1), ml.ml_end(colVals, 1, 2)))
                rowVals = ml.ml_set_cow(rowVals, ml.ml_sub(ml.ml_get(rowVals, ml.ml_colon(ml.ml_add(kk, 1), ml.ml_end(rowVals, 0, 2)), ml.ML_COLON), ml.ml_mtimes(ml.ml_get(colVals, ml.ml_get(PP, ml.ml_colon(ml.ml_add(kk, 1), nn), 1), kk), ml.ml_rdivide(ml.ml_get(rowVals, kk, ml.ML_COLON), ml.ml_get(pivotVal, kk)))), ml.ml_colon(ml.ml_add(kk, 1), ml.ml_end(rowVals, 0, 2)), ml.ML_COLON)
            if ml.ml_bool(ml.ml_eq(nn, 1)):
                rowVals = ml.ml_transpose(ml.ml_get(rowVals, ml.ML_COLON))
            if ml.ml_bool(ml.ml_not(resolvedCols)):
                colTech = techy.make(ml.sum(colVals, 2))
                resolvedCols = ml.ml_dispatch('happinessCheck', colTech, ml.ml_empty(), ml.sum(colVals, 2), colData, prefy)
            if ml.ml_bool(ml.ml_not(resolvedRows)):
                rowTech = techx.make(ml.sum(ml.ml_transpose(rowVals), 2))
                resolvedRows = ml.ml_dispatch('happinessCheck', rowTech, ml.ml_empty(), ml.sum(ml.ml_transpose(rowVals), 2), rowData, prefx)
            isHappy = ml.ml_and(resolvedRows, resolvedCols)
            sampleCheck = ml.ml_lt(ml.ml_horzcat(m, n), maxSample)
            if ml.ml_bool(ml.ml_not(ml.all(sampleCheck))):
                k = ml.find(ml.ml_not(sampleCheck))
                ml.warning('CHEBFUN:CHEBFUN2:constructor:notResolved', 'Unresolved with maximum CHEBFUN length: %u.', ml.ml_get(maxSample, ml.ml_get(k, 1)))
                failure = 1
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(colVals), 0)) or ml.ml_bool(ml.ml_eq(ml.norm(rowVals), 0)))):
            colVals = 0
            rowVals = 0
            pivotVal = ml.Inf
            pivPos = ml.ml_horzcat(0, 0)
            isHappy = 1
        g = ml.ml_setfield(g, 'pivotValues', pivotVal)
        g = ml.ml_setfield(g, 'cols', chebfun(colVals, ml.ml_get(dom, ml.ml_colon(3, 4)), prefy))
        g = ml.ml_setfield(g, 'rows', chebfun(ml.ml_transpose(rowVals), ml.ml_get(dom, ml.ml_colon(1, 2)), prefx))
        g = ml.ml_setfield(g, 'pivotLocations', pivPos)
        g = ml.ml_setfield(g, 'domain', dom)
        if ml.ml_bool(sampleTest):
            sampleOP = (lambda op=op, vectorize=vectorize: ml.ml_anon((lambda x, y: evaluate(op, x, y, vectorize)), '@(x,y)evaluate(op,x,y,vectorize)'))()
            pass_ = g.sampleTest(sampleOP, absTol, vectorize)
            if ml.ml_bool(ml.ml_not(pass_)):
                minSample = ml.ml_horzcat(gridRefine(ml.ml_get(minSample, 1), prefx), gridRefine(ml.ml_get(minSample, 2), prefy))
                isHappy = 0
    mineps = ml.min(ml.ml_getfield(prefx, 'chebfuneps'), ml.ml_getfield(prefy, 'chebfuneps'))
    g = ml.ml_dispatch('simplify', g, mineps)
    g = fixTheRank(g, fixedRank)
    return g

def constructFromDouble(op: Any = _UNSET, dom: Any = _UNSET, prefx: Any = _UNSET, prefy: Any = _UNSET, isEqui: Any = _UNSET, isTrig: Any = _UNSET) -> Any:
    if prefx is not _UNSET:
        prefx = ml.ml_copy(prefx)
    if prefy is not _UNSET:
        prefy = ml.ml_copy(prefy)
    g = ml.ml_empty()
    g = chebfun2()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.any(isEqui))) and ml.ml_bool(ml.ml_eq(ml.numel(op), 1)))):
        g = ml.ml_dispatch('constructor', g, (lambda op=op: ml.ml_anon((lambda x, y: ml.ml_add(op, ml.ml_mtimes(0, x))), '@(x,y)op+0*x'))(), dom)
        return g
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isEqui, 1))) or ml.ml_bool(ml.ml_get(isTrig, 1)))):
        x = myPoints(ml.size(op, 2), ml.ml_get(dom, ml.ml_colon(1, 2)), prefx)
    else:
        x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.size(op, 2))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isEqui, 2))) or ml.ml_bool(ml.ml_get(isTrig, 2)))):
        y = myPoints(ml.size(op, 1), ml.ml_get(dom, ml.ml_colon(3, 4)), prefy)
    else:
        y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.size(op, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    mineps = ml.min(ml.ml_getfield(ml.ml_getfield(prefx, 'cheb2Prefs'), 'chebfun2eps'), ml.ml_getfield(ml.ml_getfield(prefy, 'cheb2Prefs'), 'chebfun2eps'))
    _out_0, _out_1 = ml.ml_call_nargout(2, getTol, xx, yy, op, dom, mineps)
    relTol = _out_0
    absTol = _out_1
    prefx = ml.ml_setfield(prefx, 'chebfuneps', relTol)
    prefy = ml.ml_setfield(prefy, 'chebfuneps', relTol)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, completeACA, op, absTol, 0)
    pivotValue = _out_0
    rowValues = _out_2
    colValues = _out_3
    g = ml.ml_setfield(g, 'pivotValues', pivotValue)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isEqui, 1))) or ml.ml_bool(ml.ml_get(isTrig, 1)))):
        g = ml.ml_setfield(g, 'rows', chebfun(ml.ml_transpose(rowValues), ml.ml_get(dom, ml.ml_colon(1, 2)), prefx))
    else:
        g = ml.ml_setfield(g, 'rows', chebfun(ml.ml_transpose(rowValues), ml.ml_get(dom, ml.ml_colon(1, 2)), 'equi', prefx))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isEqui, 2))) or ml.ml_bool(ml.ml_get(isTrig, 2)))):
        g = ml.ml_setfield(g, 'cols', chebfun(colValues, ml.ml_get(dom, ml.ml_colon(3, 4)), prefy))
    else:
        g = ml.ml_setfield(g, 'cols', chebfun(colValues, ml.ml_get(dom, ml.ml_colon(3, 4)), 'equi', prefy))
    g = ml.ml_setfield(g, 'domain', dom)
    return g

def completeACA(A: Any = _UNSET, absTol: Any = _UNSET, factor: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pivotValue = ml.ml_empty()
        pivotElement = ml.ml_empty()
        rows = ml.ml_empty()
        cols = ml.ml_empty()
        ifail = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
        nx = _out_0
        ny = _out_1
        width = ml.min(nx, ny)
        pivotValue = ml.zeros(1)
        pivotElement = ml.zeros(1, 2)
        ifail = 1
        zRows = 0
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.reshape(A, ml.numel(A), 1)))
        infNorm = _out_0
        ind = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, myind2sub, ml.size(A), ind)
        row = _out_0
        col = _out_1
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(nx, ny)) and ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.max(ml.abs(ml.diag(A))), infNorm), ml.ml_neg(absTol))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.diag(A)))
            infNorm = _out_0
            ind = _out_1
            row = ind
            col = ind
        scl = infNorm
        if ml.ml_bool(ml.ml_eq(scl, 0)):
            pivotValue = 0
            rows = ml.zeros(1, ml.size(A, 2))
            cols = ml.zeros(ml.size(A, 1), 1)
            ifail = 0
        else:
            rows = ml.ml_set_cow(rows, ml.zeros(1, ml.size(A, 2)), 1, ml.ML_COLON)
            cols = ml.ml_set_cow(cols, ml.zeros(ml.size(A, 1), 1), ml.ML_COLON, 1)
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(infNorm, absTol)) and ml.ml_bool(ml.ml_lt(zRows, ml.ml_mrdivide(width, factor))))) and ml.ml_bool(ml.ml_lt(zRows, ml.min(nx, ny))))):
            rows = ml.ml_set_cow(rows, ml.ml_get(A, row, ml.ML_COLON), ml.ml_add(zRows, 1), ml.ML_COLON)
            cols = ml.ml_set_cow(cols, ml.ml_get(A, ml.ML_COLON, col), ml.ML_COLON, ml.ml_add(zRows, 1))
            PivVal = ml.ml_get(A, row, col)
            A = ml.ml_sub(A, ml.ml_mtimes(ml.ml_get(cols, ml.ML_COLON, ml.ml_add(zRows, 1)), ml.ml_rdivide(ml.ml_get(rows, ml.ml_add(zRows, 1), ml.ML_COLON), PivVal)))
            zRows = ml.ml_add(zRows, 1)
            pivotValue = ml.ml_set_cow(pivotValue, PivVal, zRows)
            pivotElement = ml.ml_set_cow(pivotElement, ml.ml_horzcat(row, col), zRows, ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(A, ml.ML_COLON)))
            infNorm = _out_0
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, myind2sub, ml.size(A), ind)
            row = _out_0
            col = _out_1
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(nx, ny)) and ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.max(ml.abs(ml.diag(A))), infNorm), ml.ml_neg(absTol))))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.diag(A)))
                infNorm = _out_0
                ind = _out_1
                row = ind
                col = ind
        if ml.ml_bool(ml.ml_le(infNorm, absTol)):
            ifail = 0
        if ml.ml_bool(ml.ml_ge(zRows, ml.ml_mrdivide(width, factor))):
            ifail = 1
        return ml.ml_return_n(_nargout, pivotValue, pivotElement, rows, cols, ifail)

def myind2sub(siz: Any = _UNSET, ndx: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        row = ml.ml_empty()
        col = ml.ml_empty()
        vi = ml.ml_add(ml.rem(ml.ml_sub(ndx, 1), ml.ml_get(siz, 1)), 1)
        col = ml.ml_add(ml.ml_mrdivide(ml.ml_sub(ndx, vi), ml.ml_get(siz, 1)), 1)
        row = ml.ml_add(ml.ml_sub(vi, 1), 1)
        return ml.ml_return_n(_nargout, row, col)

def evaluate(op: Any = _UNSET, xx: Any = _UNSET, yy: Any = _UNSET, flag: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(flag):
        vals = ml.zeros(ml.size(yy, 1), ml.size(xx, 2))
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(yy, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 2))):
                vals = ml.ml_set_cow(vals, ml.ml_get(op, ml.ml_get(xx, 1, kk), ml.ml_get(yy, jj, 1)), jj, kk)
    else:
        vals = ml.ml_get(op, xx, yy)
    return vals

def str2op(op: Any = _UNSET) -> Any:
    depvar = ml.symvar(op)
    if ml.ml_bool(ml.ml_gt(ml.numel(depvar), 2)):
        ml.error('CHEBFUN:CHEBFUN2:constructor:str2op:depvars', 'Too many dependent variables in string input.')
    elif ml.ml_bool(ml.ml_eq(ml.numel(depvar), 1)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_add(ml.real(ml.ml_cell_get(depvar, 1)), ml.ml_mtimes(1j, ml.imag(ml.ml_cell_get(depvar, 1)))), ')', op))
    elif ml.ml_bool(ml.ml_eq(ml.numel(depvar), 2)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(depvar, 1), ',', ml.ml_cell_get(depvar, 2), ')', op))
    elif ml.ml_bool(ml.isempty(depvar)):
        op = (lambda op=op: ml.ml_anon((lambda x, y: ml.ml_add(ml.str2double(op), ml.ml_mtimes(0, x))), '@(x,y)str2double(op)+0*x'))()
    else:
        ml.error('CHEBFUN2:STR2OP', 'Function as string has too many independent variables.')
    return op

def fixTheRank(g: Any = _UNSET, fixedRank: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    if ml.ml_bool(ml.ml_lt(fixedRank, 0)):
        ml.error('CHEBFUN:CHEBFUN2:constructor:fixTheRank:negative', 'Nonadaptive rank should be positive.')
    elif ml.ml_bool(fixedRank):
        if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_getfield(g, 'pivotValues')), fixedRank)):
            g = ml.ml_setfield(g, 'cols', ml.ml_get(ml.ml_getfield(g, 'cols', False), ml.ML_COLON, ml.ml_colon(1, fixedRank)))
            g = ml.ml_setfield(g, 'rows', ml.ml_get(ml.ml_getfield(g, 'rows', False), ml.ML_COLON, ml.ml_colon(1, fixedRank)))
            g = ml.ml_setfield(g, 'pivotValues', ml.ml_get(ml.ml_getfield(g, 'pivotValues', False), ml.ml_colon(1, fixedRank)))
        elif ml.ml_bool(ml.ml_lt(ml.length(ml.ml_getfield(g, 'pivotValues')), fixedRank)):
            zcols = chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'cols'), 'domain'))
            zrows = chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'rows'), 'domain'))
            for jj in ml.ml_iter(ml.ml_colon(ml.length(ml.ml_getfield(g, 'pivotValues')), ml.ml_sub(fixedRank, 1))):
                g = ml.ml_setfield(g, 'cols', ml.ml_horzcat(ml.ml_getfield(g, 'cols'), zcols))
                g = ml.ml_setfield(g, 'rows', ml.ml_horzcat(ml.ml_getfield(g, 'rows'), zrows))
                g = ml.ml_setfield(g, 'pivotValues', ml.ml_horzcat(ml.ml_getfield(g, 'pivotValues'), 0))
    return g

def points2D(m: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET, prefx: Any = _UNSET, prefy: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (m, n, dom, prefx, prefy) if _a is not _UNSET])
        xx = ml.ml_empty()
        yy = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 4)):
            prefy = prefx
        techx = prefx.tech()
        techy = prefy.tech()
        if ml.ml_bool(ml.isa(techx, 'chebtech2')):
            x = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), 2)
        elif ml.ml_bool(ml.isa(techx, 'chebtech1')):
            x = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), 1)
        elif ml.ml_bool(ml.isa(techx, 'trigtech')):
            x = trigpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
        else:
            ml.error('CHEBFUN:CHEBFUN2:constructor:points2D:tecType', 'Unrecognized technology')
        if ml.ml_bool(ml.isa(techy, 'chebtech2')):
            y = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)), 2)
        elif ml.ml_bool(ml.isa(techy, 'chebtech1')):
            y = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)), 1)
        elif ml.ml_bool(ml.isa(techy, 'trigtech')):
            y = trigpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
        else:
            ml.error('CHEBFUN:CHEBFUN2:constructor:points2D:tecType', 'Unrecognized technology')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
        xx = _out_0
        yy = _out_1
        return ml.ml_return_n(_nargout, xx, yy)

def myPoints(n: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET) -> Any:
    x = ml.ml_empty()
    tech = pref.tech()
    if ml.ml_bool(ml.isa(tech, 'chebtech2')):
        x = chebpts(n, dom, 2)
    elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
        x = chebpts(n, dom, 1)
    elif ml.ml_bool(ml.isa(tech, 'trigtech')):
        x = trigpts(n, dom)
    else:
        ml.error('CHEBFUN:CHEBFUN2:constructor:mypoints:techType', 'Unrecognized technology')
    return x

def gridRefine(grid: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        nesting = ml.ml_empty()
        tech = pref.tech()
        if ml.ml_bool(ml.isa(tech, 'chebtech2')):
            grid = ml.ml_add(ml.ml_mpower(2, ml.ml_add(ml.floor(ml.log2(grid)), 1)), 1)
            nesting = ml.ml_colon(1, grid, 2)
        elif ml.ml_bool(ml.isa(tech, 'trigtech')):
            grid = ml.ml_mpower(2, ml.floor(ml.ml_add(ml.log2(grid), 1)))
            nesting = ml.ml_colon(1, grid, 2)
        elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
            grid = ml.ml_mtimes(3, grid)
            nesting = ml.ml_colon(2, grid, 3)
        else:
            ml.error('CHEBFUN:CHEBFUN2:constructor:gridRefine:techType', 'Technology is unrecognized.')
        return ml.ml_return_n(_nargout, grid, nesting)

def getTol(xx: Any = _UNSET, yy: Any = _UNSET, vals: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        relTol = ml.ml_empty()
        absTol = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, vals)
        m = _out_0
        n = _out_1
        grid = ml.max(m, n)
        dfdx = 0
        dfdy = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool(ml.ml_gt(n, 1)))):
            dfdx = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON), 1, 2), ml.diff(ml.ml_get(xx, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON), 1, 2))
            dfdy = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1))), 1, 1), ml.diff(ml.ml_get(yy, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1))), 1, 1))
        elif ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool(ml.ml_eq(n, 1)))):
            dfdy = ml.ml_rdivide(ml.diff(vals, 1, 1), ml.diff(yy, 1, 1))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool(ml.ml_gt(n, 1)))):
            dfdx = ml.ml_rdivide(ml.diff(vals, 1, 2), ml.diff(xx, 1, 2))
        Jac_norm = ml.max(ml.max(ml.abs(ml.ml_get(dfdx, ml.ML_COLON)), ml.abs(ml.ml_get(dfdy, ml.ML_COLON))))
        vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
        relTol = ml.ml_mtimes(ml.ml_power(grid, ml.ml_mrdivide(2, 3)), pseudoLevel)
        absTol = ml.ml_mtimes(ml.ml_mtimes(ml.max(ml.abs(ml.ml_get(dom, ml.ML_COLON))), ml.max(Jac_norm, vscale)), relTol)
        return ml.ml_return_n(_nargout, relTol, absTol)

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        prefx = ml.ml_empty()
        prefy = ml.ml_empty()
        isEqui = ml.ml_empty()
        isTrig = ml.ml_empty()
        fixedRank = ml.ml_empty()
        vectorize = ml.ml_empty()
        if ml.ml_bool(ml.isa(op, 'char')):
            op = str2op(op)
        if ml.ml_bool((ml.ml_bool(ml.isa(op, 'function_handle')) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)))):
            op = (lambda op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.ml_add(x, ml.ml_mtimes(1j, y)))), '@(x,y)op(x+1i*y)'))()
        dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        fixedRank = 0
        fixedLength = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(varargin), 0)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))))):
            d = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            if ml.ml_bool(ml.ml_eq(ml.numel(d), 4)):
                dom = d
            elif ml.ml_bool(ml.ml_eq(ml.numel(d), 2)):
                if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(varargin), 0)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'double')))):
                    ends = ml.ml_cell_get(varargin, 1)
                    if ml.ml_bool(ml.ml_eq(ml.numel(ends), 2)):
                        dom = ml.ml_transpose(ml.ml_vertcat(ml.ml_get(d, ml.ML_COLON), ml.ml_get(ends, ml.ML_COLON)))
                        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
                    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(ends), 1)) or ml.ml_bool(ml.ml_eq(ml.numel(ends), 4)))):
                        fixedLength = 1
                        m = ml.ml_get(d, 1)
                        n = ml.ml_get(d, 2)
                    else:
                        ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:domain', 'Domain not valid or fully determined.')
                else:
                    fixedLength = 1
                    m = ml.ml_get(d, 1)
                    n = ml.ml_get(d, 2)
            elif ml.ml_bool(ml.ml_eq(ml.numel(d), 1)):
                fixedRank = d
            else:
                ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:unknown', 'Unknown optional arguments for constructor.')
        if ml.ml_bool(fixedLength):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(m, 0)) or ml.ml_bool(ml.ml_le(n, 0)))) or ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.abs(ml.round(m)), m), ml.eps)))) or ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.abs(ml.round(n)), n), ml.eps)))):
                ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:domain2', ml.ml_horzcat('When constructing with fixed lengths, the values ', 'for the lengths must be positive integers.'))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(fixedRank, 0)) or ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.abs(ml.round(fixedRank)), fixedRank), ml.eps)))):
            ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:domain3', ml.ml_horzcat('When constructing with a fixed rank, the value must ', 'be a positive integer.'))
        if ml.ml_bool(ml.any(ml.isinf(dom))):
            ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:infDomain', 'Chebfun2 cannot approximation functions on infinite domains.')
        isPref = ml.cellfun(ml.ml_anon((lambda p: (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.iscell(p)) and ml.ml_bool(ml.ml_lt(ml.numel(p), 3)))) and ml.ml_bool(ml.any(ml.cellfun(ml.ml_anon((lambda q: ml.isa(q, 'chebfunpref')), "@(q)isa(q,'chebfunpref')"), p))))) or ml.ml_bool(ml.isa(p, 'chebfunpref')))), "@(p)(iscell(p)&&numel(p)<3&&any(cellfun(@(q)isa(q,'chebfunpref'),p)))||isa(p,'chebfunpref')"), varargin)
        prefx = chebfunpref()
        prefy = chebfunpref()
        if ml.ml_bool(ml.any(isPref)):
            args = ml.ml_get(varargin, isPref)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isPref)
            if ml.ml_bool(ml.iscell(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)))):
                if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 1), 'chebfunpref')):
                    prefx = ml.ml_cell_get(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 1)
                if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 2), 'chebfunpref')):
                    prefy = ml.ml_cell_get(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 2)
            else:
                prefx = ml.ml_cell_get(args, ml.ml_end(args, 0, 1))
                prefy = ml.ml_cell_get(args, ml.ml_end(args, 0, 1))
        isEqui = ml.ml_horzcat(ml.false, ml.false)
        match = ml.cellfun(ml.ml_anon((lambda p: ml.any(ml.strcmpi(p, ml.ml_cell(('equi', 'equix', 'equiy'))))), "@(p)any(strcmpi(p,{'equi','equix','equiy'}))"), varargin)
        if ml.ml_bool(ml.any(match)):
            args = ml.ml_get(varargin, match)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), match)
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 'equix')):
                isEqui = ml.ml_horzcat(ml.true, ml.false)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 'equiy')):
                isEqui = ml.ml_horzcat(ml.false, ml.true)
            else:
                isEqui = ml.ml_horzcat(ml.true, ml.true)
        match = ml.cellfun(ml.ml_anon((lambda p: ml.any(ml.strcmpi(p, ml.ml_cell(('trig', 'trigx', 'trigy', 'periodic', 'periodicx', 'periodicy'))))), "@(p)any(strcmpi(p,{'trig','trigx','trigy','periodic','periodicx','periodicy'}))"), varargin)
        if ml.ml_bool(ml.any(match)):
            args = ml.ml_get(varargin, match)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), match)
            if ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), ml.ml_cell(('trigx', 'periodicx'))))):
                isTrig = ml.ml_horzcat(ml.true, ml.false)
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), ml.ml_cell(('trigy', 'periodicy'))))):
                isTrig = ml.ml_horzcat(ml.false, ml.true)
            else:
                isTrig = ml.ml_horzcat(ml.true, ml.true)
            if ml.ml_bool(ml.ml_get(isTrig, 1)):
                prefx = ml.ml_setfield(prefx, 'tech', trigtech)
            if ml.ml_bool(ml.ml_get(isTrig, 2)):
                prefy = ml.ml_setfield(prefy, 'tech', trigtech)
        else:
            isTrig = ml.ml_horzcat(ml.isa(prefx.tech(), 'trigtech'), ml.isa(prefy.tech(), 'trigtech'))
        isEpsGiven = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strcmpi(p, 'eps')), "@(p)strcmpi(p,'eps')"), varargin))
        if ml.ml_bool(isEpsGiven):
            pseudoLevel = ml.ml_cell_get(varargin, ml.ml_add(isEpsGiven, 1))
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_add(isEpsGiven, ml.ml_colon(0, 1)))
        else:
            pseudoLevel = 0
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(prefx, 'cheb2Prefs'), 'chebfun2eps', ml.max(ml.ml_getfield(ml.ml_getfield(prefx, 'cheb2Prefs'), 'chebfun2eps'), pseudoLevel))
        prefx = ml.ml_setfield(prefx, 'cheb2Prefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(prefy, 'cheb2Prefs'), 'chebfun2eps', ml.max(ml.ml_getfield(ml.ml_getfield(prefy, 'cheb2Prefs'), 'chebfun2eps'), pseudoLevel))
        prefy = ml.ml_setfield(prefy, 'cheb2Prefs', _nested_tmp)
        vectorize = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strncmpi(p, 'vectori', 7)), "@(p)strncmpi(p,'vectori',7)"), varargin))
        if ml.ml_bool(vectorize):
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), vectorize)
            vectorize = ml.true
        else:
            vectorize = ml.false
        if ml.ml_bool((ml.ml_bool(ml.ml_not(vectorize)) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            mineps = ml.min(ml.ml_getfield(prefx, 'chebfuneps'), ml.ml_getfield(prefy, 'chebfuneps'))
            _out_0, _out_1 = ml.ml_call_nargout(2, vectorCheck, op, dom, mineps)
            vectorize = _out_0
            op = _out_1
        if ml.ml_bool((ml.ml_bool(fixedLength) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            x = myPoints(m, ml.ml_get(dom, ml.ml_colon(1, 2)), prefx)
            y = myPoints(n, ml.ml_get(dom, ml.ml_colon(3, 4)), prefy)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
            xx = _out_0
            yy = _out_1
            if ml.ml_bool(ml.isa(op, 'chebfun2')):
                op = ml.feval(op, xx, yy)
            else:
                op = evaluate(op, xx, yy, vectorize)
        isPadua = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strcmpi(p, 'padua')), "@(p)strcmpi(p,'padua')"), varargin))
        if ml.ml_bool(isPadua):
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isPadua)
            op = chebfun2.paduaVals2coeffs(op)
            op = chebfun2.coeffs2vals(op)
        match = ml.cellfun(ml.ml_anon((lambda p: ml.any(ml.strcmpi(p, ml.ml_cell(('coeffs', 'coeffsx', 'coeffsy'))))), "@(p)any(strcmpi(p,{'coeffs','coeffsx','coeffsy'}))"), varargin)
        if ml.ml_bool(ml.any(match)):
            args = ml.ml_get(varargin, match)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), match)
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 'coeffsx')):
                isCoeffs = ml.ml_horzcat(ml.true, ml.false)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, ml.ml_end(args, 0, 1)), 'coeffsy')):
                isCoeffs = ml.ml_horzcat(ml.false, ml.true)
            else:
                isCoeffs = ml.ml_horzcat(ml.true, ml.true)
            if ml.ml_bool(ml.ml_not((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(prefx.tech(), 'chebtech2')) or ml.ml_bool(ml.isa(prefy.tech(), 'chebtech2')))) or ml.ml_bool(ml.isa(prefx.tech(), 'chebtech1')))) or ml.ml_bool(ml.isa(prefy.tech(), 'chebtech1')))) or ml.ml_bool(ml.isa(prefx.tech(), 'trigtech')))) or ml.ml_bool(ml.isa(prefy.tech(), 'trigtech'))))):
                ml.error('CHEBFUN:CHEBFUN2:constructor:parseInputs:techType', 'Unrecognized technology')
            transformX = ml.ml_anon((lambda x: x), '@(x)x')
            transformY = ml.ml_anon((lambda y: y), '@(y)y')
            if ml.ml_bool(ml.ml_get(isCoeffs, 1)):
                transformX = ml.str2func(ml.ml_horzcat(ml.func2str(ml.ml_getfield(prefx, 'tech')), '.coeffs2vals'))
            if ml.ml_bool(ml.ml_get(isCoeffs, 2)):
                transformY = ml.str2func(ml.ml_horzcat(ml.func2str(ml.ml_getfield(prefy, 'tech')), '.coeffs2vals'))
            op = ml.ml_transpose(ml.ml_get(transformX, ml.ml_transpose(ml.ml_get(transformY, op))))
        return ml.ml_return_n(_nargout, op, dom, prefx, prefy, isEqui, isTrig, fixedRank, vectorize)

def vectorCheck(op: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vectorize = ml.ml_empty()
        B = ml.ml_empty()
        def throwVectorWarning() -> Any:
            ml.warning('CHEBFUN:CHEBFUN2:constructor:vectorize', ml.ml_horzcat('Function did not correctly evaluate on an array.\\n', "Turning on the 'vectorize' flag. Did you intend this?\\n", "Use the 'vectorize' flag in the CHEBFUN2 constructor\\n", 'call to avoid this warning message.'))
            return None

        vectorize = ml.false
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(3, 4)))
        xx = _out_0
        yy = _out_1
        if ml.ml_bool(ml.isa(op, 'chebfun2')):
            vectorize = ml.false
            return ml.ml_return_n(_nargout, vectorize, op)
        try:
            A = ml.ml_get(op, xx, yy)
        except Exception:
            throwVectorWarning()
            vectorize = ml.true
            return ml.ml_return_n(_nargout, vectorize, op)
        if ml.ml_bool(ml.isscalar(A)):
            op = (lambda op=op: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_get(op, x, y), ml.ml_mtimes(0, x)), ml.ml_mtimes(0, y))), '@(x,y)op(x,y)+0*x+0*y'))()
            A = ml.ml_get(op, xx, yy)
        B = ml.zeros(2)
        for j in ml.ml_iter(ml.ml_colon(1, 2)):
            for k in ml.ml_iter(ml.ml_colon(1, 2)):
                B = ml.ml_set_cow(B, ml.ml_get(op, ml.ml_get(dom, j), ml.ml_get(dom, ml.ml_add(2, k))), j, k)
        if ml.ml_bool(ml.any(ml.any(ml.ml_gt(ml.abs(ml.ml_sub(A, ml.ml_transpose(B))), ml.min(ml.ml_mtimes(1000, pseudoLevel), 1e-4))))):
            throwVectorWarning()
            vectorize = ml.true
        return ml.ml_return_n(_nargout, vectorize, op)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebfun3classic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
from ._private.sampleTest import sampleTest as _priv_sampleTest

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfun3classic(f: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET, dom: Any = _UNSET, vectorize: Any = _UNSET, fiberDim: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    PI2D = ml.ml_empty()
    PI3D = ml.ml_empty()
    colsChebtech = ml.ml_empty()
    colsData = ml.ml_empty()
    colsValues = ml.ml_empty()
    diagValues2D = ml.ml_empty()
    fiber3Chebtech = ml.ml_empty()
    fibersValues = ml.ml_empty()
    pivPos2D = ml.ml_empty()
    rowsChebtech = ml.ml_empty()
    rowsData = ml.ml_empty()
    rowsValues = ml.ml_empty()
    tubesData = ml.ml_empty()
    tech = pref.tech()
    tpref = ml.ml_getfield(tech, 'techPref')
    grid = ml.ml_getfield(tpref, 'minSamples')
    maxSample = ml.ml_getfield(tpref, 'maxLength')
    maxSamplePhase1 = 363
    prefStruct = ml.ml_getfield(pref, 'cheb3Prefs')
    maxRank = ml.ml_getfield(prefStruct, 'maxRank')
    pseudoLevel = ml.ml_getfield(prefStruct, 'chebfun3eps')
    passSampleTest = ml.ml_getfield(prefStruct, 'sampleTest')
    if ml.ml_bool(ml.isempty(fiberDim)):
        fiberDim = dimCluster(op, dom, vectorize, pref)
    if ml.ml_bool(ml.ml_eq(fiberDim, 1)):
        op = (lambda op=op: ml.ml_anon((lambda y, z, x: ml.ml_get(op, x, y, z)), '@(y,z,x)op(x,y,z)'))()
        dom = ml.ml_horzcat(ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_get(dom, 5), ml.ml_get(dom, 6), ml.ml_get(dom, 1), ml.ml_get(dom, 2))
    elif ml.ml_bool(ml.ml_eq(fiberDim, 2)):
        op = (lambda op=op: ml.ml_anon((lambda z, x, y: ml.ml_get(op, x, y, z)), '@(z,x,y)op(x,y,z)'))()
        dom = ml.ml_horzcat(ml.ml_get(dom, 5), ml.ml_get(dom, 6), ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 4))
    isHappy = 0
    failure = 0
    while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
        out = tech.tensorGrid(ml.ml_horzcat(grid, grid, grid), dom)
        xx = ml.ml_cell_get(out, 1)
        yy = ml.ml_cell_get(out, 2)
        zz = ml.ml_cell_get(out, 3)
        grid2D = grid
        vals = evaluate(op, xx, yy, zz, vectorize)
        vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
        if ml.ml_bool(ml.isinf(vscale)):
            ml.error('CHEBFUN:CHEBFUN3:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(vals, ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBFUN3:constructor:nan', 'Function returned NaN when evaluated')
        factor = ml.ml_mtimes(2, ml.sqrt(2))
        _out_0, _out_1 = ml.ml_call_nargout(2, getTol3D, xx, yy, zz, vals, grid, dom, pseudoLevel)
        relTol = _out_0
        absTol = _out_1
        pref = ml.ml_setfield(pref, 'chebfuneps', relTol)
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, completeACA3D, vals, absTol, factor, dom, pref)
        colsValues = _out_0
        rowsValues = _out_1
        pivotVals2D = _out_2
        pivotIndices2D = _out_3
        fibersValues = _out_4
        pivotVals3D = _out_5
        pivotIndices3D = _out_6
        iFail3D = _out_7
        iFail2D = _out_8
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(iFail3D) or ml.ml_bool(iFail2D))) and ml.ml_bool(ml.ml_lt(grid, maxSamplePhase1)))):
            if ml.ml_bool(iFail3D):
                grid = gridRefinePhase1(grid, pref)
                out = tech.tensorGrid(ml.ml_horzcat(grid, grid, grid), dom)
                xx = ml.ml_cell_get(out, 1)
                yy = ml.ml_cell_get(out, 2)
                zz = ml.ml_cell_get(out, 3)
            elif ml.ml_bool(iFail2D):
                grid2D = gridRefinePhase1(grid2D, pref)
                out = tech.tensorGrid(ml.ml_horzcat(grid2D, grid2D, grid), dom)
                xx = ml.ml_cell_get(out, 1)
                yy = ml.ml_cell_get(out, 2)
                zz = ml.ml_cell_get(out, 3)
            vals = evaluate(op, xx, yy, zz, vectorize)
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol3D, xx, yy, zz, vals, grid, dom, pseudoLevel)
            relTol = _out_0
            absTol = _out_1
            pref = ml.ml_setfield(pref, 'chebfuneps', relTol)
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, completeACA3D, vals, absTol, factor, dom, pref)
            colsValues = _out_0
            rowsValues = _out_1
            pivotVals2D = _out_2
            pivotIndices2D = _out_3
            fibersValues = _out_4
            pivotVals3D = _out_5
            pivotIndices3D = _out_6
            iFail3D = _out_7
            iFail2D = _out_8
        if ml.ml_bool(ml.ml_gt(ml.numel(pivotVals3D), maxRank)):
            ml.warning('CHEBFUN:CHEBFUN3:constructor:rank', 'Not a low-rank function.')
            failure = 1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, happinessCheckBTD, fibersValues, colsValues, rowsValues, dom, pref, tech)
        resolvedTubs = _out_0
        resolvedCols = _out_1
        resolvedRows = _out_2
        isHappy = ml.ml_and(ml.ml_and(resolvedCols, resolvedRows), resolvedTubs)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, vals)
        gridX = _out_0
        gridY = _out_1
        gridZ = _out_2
        sepRank = ml.numel(pivotVals3D)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(pivotVals3D), 1)) and ml.ml_bool(ml.ml_eq(pivotVals3D, 0)))):
            isHappy = 1
        else:
            pivPos3D = ml.ml_horzcat(ml.ml_get(xx, ml.ml_get(pivotIndices3D, ml.ML_COLON, 1), 1, 1), ml.ml_transpose(ml.ml_get(yy, 1, ml.ml_get(pivotIndices3D, ml.ML_COLON, 2), 1)), ml.squeeze(ml.ml_get(zz, 1, 1, ml.ml_get(pivotIndices3D, ml.ML_COLON, 3))))
            PI3D = pivotIndices3D
            for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                pivPos2D = ml.ml_cell_set(pivPos2D, ml.ml_horzcat(ml.ml_get(xx, ml.ml_get(ml.ml_cell_get(pivotIndices2D, k), ml.ML_COLON, 1), 1, 1), ml.ml_transpose(ml.ml_get(yy, 1, ml.ml_get(ml.ml_cell_get(pivotIndices2D, k), ml.ML_COLON, 2), 1))), k)
            PI2D = pivotIndices2D
            diagValues2D = ml.cell(sepRank, 1)
            for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                diagValues2D = ml.ml_cell_set(diagValues2D, ml.diag(ml.ml_rdivide(1, ml.ml_cell_get(pivotVals2D, k))), k)
        grid_Phase1 = grid
        failure = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
            m = gridX
            n = gridY
            p = gridZ
            if ml.ml_bool(ml.ml_not(resolvedTubs)):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefinePhase2, p, pref)
                p = _out_0
                nesting = _out_1
                Z = tech.tensorGrid(p, ml.ml_get(dom, ml.ml_colon(5, 6)))
                fibersValues = ml.zeros(p, sepRank)
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(pivPos3D, k, 1), ml.ml_get(pivPos3D, k, 2), Z)
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    fibersValues = ml.ml_set_cow(fibersValues, ml.squeeze(evaluate(op, xx, yy, zz, vectorize)), ml.ML_COLON, k)
                PI3D = ml.ml_set_cow(PI3D, ml.ml_get(nesting, ml.ml_get(PI3D, ml.ML_COLON, 3)), ml.ML_COLON, 3)
            else:
                fibersValues = ml.zeros(p, sepRank)
                Z = tech.tensorGrid(p, ml.ml_get(dom, ml.ml_colon(5, 6)))
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(pivPos3D, k, 1), ml.ml_get(pivPos3D, k, 2), Z)
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    fibersValues = ml.ml_set_cow(fibersValues, ml.squeeze(evaluate(op, xx, yy, zz, vectorize)), ml.ML_COLON, k)
            if ml.ml_bool((ml.ml_bool(ml.ml_not(resolvedCols)) and ml.ml_bool(resolvedRows))):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefinePhase2, m, pref)
                m = _out_0
                nesting = _out_1
                X = tech.tensorGrid(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
                Y = tech.tensorGrid(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
                colsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, X, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 2), ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    colsValues = ml.ml_cell_set(colsValues, evaluate(op, xx, yy, zz, vectorize), k)
                rowsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 1), Y, ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    rowsValues = ml.ml_cell_set(rowsValues, ml.ml_transpose(evaluate(op, xx, yy, zz, vectorize)), k)
                PI3D = ml.ml_set_cow(PI3D, ml.ml_get(nesting, ml.ml_get(PI3D, ml.ML_COLON, 1)), ml.ML_COLON, 1)
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PI2D, k), ml.ml_get(nesting, ml.ml_get(ml.ml_cell_get(PI2D, k), ml.ML_COLON, 1)), ml.ML_COLON, 1)
                    PI2D = ml.ml_cell_set(PI2D, _nested_tmp, k)
            elif ml.ml_bool((ml.ml_bool(resolvedCols) and ml.ml_bool(ml.ml_not(resolvedRows)))):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefinePhase2, n, pref)
                n = _out_0
                nesting = _out_1
                X = tech.tensorGrid(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
                Y = tech.tensorGrid(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
                colsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, X, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 2), ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    colsValues = ml.ml_cell_set(colsValues, evaluate(op, xx, yy, zz, vectorize), k)
                rowsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 1), Y, ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    rowsValues = ml.ml_cell_set(rowsValues, ml.ml_transpose(evaluate(op, xx, yy, zz, vectorize)), k)
                PI3D = ml.ml_set_cow(PI3D, ml.ml_get(nesting, ml.ml_get(PI3D, ml.ML_COLON, 2)), ml.ML_COLON, 2)
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PI2D, k), ml.ml_get(nesting, ml.ml_get(ml.ml_cell_get(PI2D, k), ml.ML_COLON, 2)), ml.ML_COLON, 2)
                    PI2D = ml.ml_cell_set(PI2D, _nested_tmp, k)
            elif ml.ml_bool((ml.ml_bool(ml.ml_not(resolvedCols)) and ml.ml_bool(ml.ml_not(resolvedRows)))):
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefinePhase2, m, pref)
                m = _out_0
                nesting1 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, gridRefinePhase2, n, pref)
                n = _out_0
                nesting2 = _out_1
                X = tech.tensorGrid(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
                Y = tech.tensorGrid(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
                colsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, X, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 2), ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    colsValues = ml.ml_cell_set(colsValues, evaluate(op, xx, yy, zz, vectorize), k)
                rowsValues = ml.ml_cell()
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(ml.ml_cell_get(pivPos2D, k), ml.ML_COLON, 1), Y, ml.ml_get(pivPos3D, k, 3))
                    xx = _out_0
                    yy = _out_1
                    zz = _out_2
                    rowsValues = ml.ml_cell_set(rowsValues, ml.ml_transpose(evaluate(op, xx, yy, zz, vectorize)), k)
                PI3D = ml.ml_set_cow(PI3D, ml.ml_get(nesting1, ml.ml_get(PI3D, ml.ML_COLON, 1)), ml.ML_COLON, 1)
                PI3D = ml.ml_set_cow(PI3D, ml.ml_get(nesting2, ml.ml_get(PI3D, ml.ML_COLON, 2)), ml.ML_COLON, 2)
                for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PI2D, k), ml.ml_get(nesting1, ml.ml_get(ml.ml_cell_get(PI2D, k), ml.ML_COLON, 1)), ml.ML_COLON, 1)
                    PI2D = ml.ml_cell_set(PI2D, _nested_tmp, k)
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PI2D, k), ml.ml_get(nesting2, ml.ml_get(ml.ml_cell_get(PI2D, k), ml.ML_COLON, 2)), ml.ML_COLON, 2)
                    PI2D = ml.ml_cell_set(PI2D, _nested_tmp, k)
            for kk in ml.ml_iter(ml.ml_colon(1, sepRank)):
                jj = kk
                nn2D = ml.numel(ml.ml_cell_get(pivotVals2D, jj))
                if ml.ml_bool((ml.ml_bool(ml.ml_not(resolvedCols)) or ml.ml_bool(ml.ml_not(resolvedRows)))):
                    for iii in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nn2D, 1))):
                        _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(colsValues, jj), ml.ml_sub(ml.ml_get(ml.ml_cell_get(colsValues, jj), ml.ML_COLON, ml.ml_colon(ml.ml_add(iii, 1), ml.ml_end(ml.ml_cell_get(colsValues, jj), 1, 2))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(ml.ml_cell_get(colsValues, jj), ml.ML_COLON, iii), ml.ml_get(ml.ml_cell_get(diagValues2D, jj), iii, iii)), ml.ml_transpose(ml.ml_get(ml.ml_cell_get(rowsValues, jj), ml.ml_get(ml.ml_cell_get(PI2D, jj), ml.ml_colon(ml.ml_add(iii, 1), nn2D), 2), iii)))), ml.ML_COLON, ml.ml_colon(ml.ml_add(iii, 1), ml.ml_end(ml.ml_cell_get(colsValues, jj), 1, 2)))
                        colsValues = ml.ml_cell_set(colsValues, _nested_tmp, jj)
                        _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(rowsValues, jj), ml.ml_sub(ml.ml_get(ml.ml_cell_get(rowsValues, jj), ml.ML_COLON, ml.ml_colon(ml.ml_add(iii, 1), ml.ml_end(ml.ml_cell_get(rowsValues, jj), 1, 2))), ml.ml_transpose(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(ml.ml_cell_get(colsValues, jj), ml.ml_get(ml.ml_cell_get(PI2D, jj), ml.ml_colon(ml.ml_add(iii, 1), nn2D), 1), iii), ml.ml_get(ml.ml_cell_get(diagValues2D, jj), iii, iii)), ml.ml_transpose(ml.ml_get(ml.ml_cell_get(rowsValues, jj), ml.ML_COLON, iii))))), ml.ML_COLON, ml.ml_colon(ml.ml_add(iii, 1), ml.ml_end(ml.ml_cell_get(rowsValues, jj), 1, 2)))
                        rowsValues = ml.ml_cell_set(rowsValues, _nested_tmp, jj)
                if ml.ml_bool((ml.ml_bool(ml.ml_not(resolvedCols)) or ml.ml_bool(ml.ml_not(resolvedRows)))):
                    for ii in ml.ml_iter(ml.ml_colon(ml.ml_add(kk, 1), sepRank)):
                        colsValues = ml.ml_cell_set(colsValues, ml.ml_sub(ml.ml_cell_get(colsValues, ii), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_cell_get(colsValues, kk), ml.ml_cell_get(diagValues2D, kk)), ml.ml_transpose(ml.ml_get(ml.ml_cell_get(rowsValues, kk), ml.ml_get(ml.ml_cell_get(PI2D, ii), ml.ML_COLON, 2), ml.ML_COLON))), ml.ml_rdivide(ml.ml_get(fibersValues, ml.ml_get(PI3D, ii, 3), kk), ml.ml_get(pivotVals3D, kk)))), ii)
                    for ii in ml.ml_iter(ml.ml_colon(ml.ml_add(kk, 1), sepRank)):
                        rowsValues = ml.ml_cell_set(rowsValues, ml.ml_sub(ml.ml_cell_get(rowsValues, ii), ml.ml_mtimes(ml.ml_transpose(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(ml.ml_cell_get(colsValues, kk), ml.ml_get(ml.ml_cell_get(PI2D, ii), ml.ML_COLON, 1), ml.ML_COLON), ml.ml_cell_get(diagValues2D, kk)), ml.ml_transpose(ml.ml_cell_get(rowsValues, kk)))), ml.ml_rdivide(ml.ml_get(fibersValues, ml.ml_get(PI3D, ii, 3), kk), ml.ml_get(pivotVals3D, kk)))), ii)
                for ii in ml.ml_iter(ml.ml_colon(ml.ml_add(kk, 1), sepRank)):
                    fibersValues = ml.ml_set_cow(fibersValues, ml.ml_sub(ml.ml_get(fibersValues, ml.ML_COLON, ii), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(ml.ml_cell_get(colsValues, kk), ml.ml_get(PI3D, ii, 1), ml.ML_COLON), ml.ml_cell_get(diagValues2D, kk)), ml.ml_transpose(ml.ml_get(ml.ml_cell_get(rowsValues, kk), ml.ml_get(PI3D, ii, 2), ml.ML_COLON))), ml.ml_rdivide(ml.ml_get(fibersValues, ml.ML_COLON, kk), ml.ml_get(pivotVals3D, kk)))), ml.ML_COLON, ii)
            colsData = ml.ml_setfield(colsData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.inf))
            colsData = ml.ml_setfield(colsData, 'vscale', ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(colsValues, 1), ml.ML_COLON))))
            if ml.ml_bool(ml.ml_not(resolvedCols)):
                colsChebtech = tech.make(ml.ml_cell_get(colsValues, 1), colsData)
                colsChebtech = ml.ml_setfield(colsChebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(colsChebtech, 'coeffs')), 2))
                resolvedCols = ml.ml_dispatch('happinessCheck', colsChebtech, ml.ml_empty(), ml.ml_getfield(colsChebtech, 'coeffs'), ml.ml_empty(), pref)
            rowsData = ml.ml_setfield(rowsData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.inf))
            rowsData = ml.ml_setfield(rowsData, 'vscale', ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(rowsValues, 1), ml.ML_COLON))))
            if ml.ml_bool(ml.ml_not(resolvedRows)):
                rowsChebtech = tech.make(ml.ml_cell_get(rowsValues, 1), rowsData)
                rowsChebtech = ml.ml_setfield(rowsChebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(rowsChebtech, 'coeffs')), 2))
                resolvedRows = ml.ml_dispatch('happinessCheck', rowsChebtech, ml.ml_empty(), ml.ml_getfield(rowsChebtech, 'coeffs'), ml.ml_empty(), pref)
            tubesData = ml.ml_setfield(tubesData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(5, 6)), ml.inf))
            tubesData = ml.ml_setfield(tubesData, 'vscale', ml.max(ml.abs(ml.ml_get(fibersValues, ml.ML_COLON))))
            if ml.ml_bool(ml.ml_not(resolvedTubs)):
                fiber3Chebtech = tech.make(fibersValues, tubesData)
                fiber3Chebtech = ml.ml_setfield(fiber3Chebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(fiber3Chebtech, 'coeffs')), 2))
                resolvedTubs = ml.ml_dispatch('happinessCheck', fiber3Chebtech, ml.ml_empty(), ml.ml_getfield(fiber3Chebtech, 'coeffs'), ml.ml_empty(), pref)
            isHappy = ml.ml_and(ml.ml_and(resolvedCols, resolvedRows), resolvedTubs)
            if ml.ml_bool(ml.ml_not(resolvedCols)):
                gridX = gridRefinePhase2(gridX, pref)
            else:
                gridX = m
            if ml.ml_bool(ml.ml_not(resolvedRows)):
                gridY = gridRefinePhase2(gridY, pref)
            else:
                gridY = n
            if ml.ml_bool(ml.ml_not(resolvedTubs)):
                gridZ = gridRefinePhase2(gridZ, pref)
            else:
                gridZ = p
            if ml.ml_bool(ml.ml_ge(ml.max(ml.ml_horzcat(gridX, gridY, gridZ)), maxSample)):
                ml.warning('CHEBFUN:CHEBFUN3:constructor:notResolved', 'Unresolved with maximum CHEBFUN3 length: %u.', maxSample)
                failure = 1
            grid = ml.min(ml.ml_horzcat(m, n, p))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_cell_get(colsValues, 1)), 0)) or ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_cell_get(rowsValues, 1)), 0)))) or ml.ml_bool(ml.ml_eq(ml.norm(fibersValues), 0)))):
            fibersValues = ml.zeros(grid, 1)
            colsValues = ml.ml_cell_set(colsValues, ml.zeros(grid, 1), 1)
            rowsValues = ml.ml_cell_set(rowsValues, ml.zeros(grid, 1), 1)
            diagValues2D = ml.ml_cell_set(diagValues2D, 0, 1)
            pivotVals3D = ml.Inf
            isHappy = 1
        if ml.ml_bool((ml.ml_bool(isHappy) or ml.ml_bool(failure))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, btd2tucker, colsValues, rowsValues, diagValues2D, pivotVals3D, absTol)
            core = _out_0
            colsValues = _out_1
            rowsValues = _out_2
        f = ml.ml_setfield(f, 'cols', chebfun(colsValues, ml.ml_get(dom, ml.ml_colon(1, 2)), pref))
        f = ml.ml_setfield(f, 'rows', chebfun(rowsValues, ml.ml_get(dom, ml.ml_colon(3, 4)), pref))
        f = ml.ml_setfield(f, 'tubes', chebfun(fibersValues, ml.ml_get(dom, ml.ml_colon(5, 6)), pref))
        f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
        f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
        f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'tubes'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
        f = ml.ml_setfield(f, 'core', core)
        f = ml.ml_setfield(f, 'domain', dom)
        if ml.ml_bool(passSampleTest):
            sampleOP = (lambda op=op, vectorize=vectorize: ml.ml_anon((lambda x, y, z: evaluate(op, x, y, z, vectorize)), '@(x,y,z)evaluate(op,x,y,z,vectorize)'))()
            pass_ = _priv_sampleTest(f, sampleOP, absTol, vectorize)
            if ml.ml_bool(ml.ml_not(pass_)):
                isHappy = 0
        if ml.ml_bool(ml.ml_not(isHappy)):
            grid = gridRefinePhase1(grid_Phase1, pref)
    if ml.ml_bool(ml.ml_eq(fiberDim, 1)):
        f = ml.permute(f, ml.ml_horzcat(3, 1, 2))
    elif ml.ml_bool(ml.ml_eq(fiberDim, 2)):
        f = ml.permute(f, ml.ml_horzcat(2, 3, 1))
    return f

def btd2tucker(colsValues: Any = _UNSET, rowsValues: Any = _UNSET, diagValues2D: Any = _UNSET, pivotVals3D: Any = _UNSET, absTol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        core = ml.ml_empty()
        colsTucker = ml.ml_empty()
        rowsTucker = ml.ml_empty()
        sizeIndex = ml.ml_empty()
        allCols = ml.ml_empty()
        allRows = ml.ml_empty()
        allDiags = ml.ml_empty()
        nn = ml.numel(pivotVals3D)
        sizeIndex = ml.zeros(nn, 1)
        for kkk in ml.ml_iter(ml.ml_colon(1, nn)):
            sizeIndex = ml.ml_set_cow(sizeIndex, ml.size(ml.ml_cell_get(rowsValues, kkk), 2), kkk)
            allCols = ml.ml_horzcat(allCols, ml.ml_cell_get(colsValues, kkk))
            allRows = ml.ml_horzcat(allRows, ml.ml_cell_get(rowsValues, kkk))
            allDiags = ml.ml_vertcat(allDiags, ml.diag(ml.ml_cell_get(diagValues2D, kkk)))
        sizeIndex = ml.cumsum(ml.ml_vertcat(0, sizeIndex))
        if ml.ml_bool(ml.ml_gt(ml.size(allCols, 2), 1)):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, completeACA2D, allCols, absTol, 0)
            Su = _out_0
            Vu = _out_2
            colsTucker = _out_3
            Vu = ml.ml_mtimes(Vu, ml.diag(ml.ml_rdivide(1, Su)))
        else:
            colsTucker = allCols
            Vu = 1
        if ml.ml_bool(ml.ml_gt(ml.size(allRows, 2), 1)):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, completeACA2D, allRows, absTol, 0)
            Sv = _out_0
            Vv = _out_2
            rowsTucker = _out_3
            Vv = ml.ml_mtimes(Vv, ml.diag(ml.ml_rdivide(1, Sv)))
        else:
            rowsTucker = allRows
            Vv = 1
        core = ml.zeros(ml.size(colsTucker, 2), ml.size(rowsTucker, 2), nn)
        for kkk in ml.ml_iter(ml.ml_colon(1, nn)):
            core = ml.ml_set_cow(core, ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_transpose(ml.ml_get(Vu, ml.ml_colon(ml.ml_add(ml.ml_get(sizeIndex, kkk), 1), ml.ml_get(sizeIndex, ml.ml_add(kkk, 1))), ml.ML_COLON)), ml.diag(ml.ml_get(allDiags, ml.ml_colon(ml.ml_add(ml.ml_get(sizeIndex, kkk), 1), ml.ml_get(sizeIndex, ml.ml_add(kkk, 1)))))), ml.ml_get(Vv, ml.ml_colon(ml.ml_add(ml.ml_get(sizeIndex, kkk), 1), ml.ml_get(sizeIndex, ml.ml_add(kkk, 1))), ml.ML_COLON)), ml.ml_get(pivotVals3D, kkk)), ml.ML_COLON, ml.ML_COLON, kkk)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(allCols, ml.ML_COLON))), 0)) or ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(allRows, ml.ML_COLON))), 0)))):
            core = 0
        return ml.ml_return_n(_nargout, core, colsTucker, rowsTucker)

def GetTol2D(xx: Any = _UNSET, yy: Any = _UNSET, vals: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    absTol = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, vals)
    m = _out_0
    n = _out_1
    grid = ml.max(m, n)
    relTol = ml.ml_mtimes(ml.ml_mpower(grid, ml.ml_mrdivide(4, 5)), pseudoLevel)
    dfdx = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1))), 1, 1), ml.diff(ml.ml_get(xx, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1))), 1, 1))
    dfdy = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON), 1, 2), ml.diff(ml.ml_get(yy, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON), 1, 2))
    gradNorms = ml.ml_horzcat(ml.max(ml.abs(ml.ml_get(dfdx, ml.ML_COLON))), ml.max(ml.abs(ml.ml_get(dfdy, ml.ML_COLON))))
    if ml.ml_bool(ml.isempty(gradNorms)):
        gradNorms = 1
    vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
    domDiff = ml.ml_horzcat(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))))
    absTol = ml.ml_mtimes(ml.max(ml.max(ml.ml_times(gradNorms, domDiff)), vscale), relTol)
    return absTol

def chebfun2ACA(op: Any = _UNSET, tol: Any = _UNSET, factor: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        col = ml.ml_empty()
        pivotVals = ml.ml_empty()
        row = ml.ml_empty()
        pivotLoc = ml.ml_empty()
        ifail2D = ml.ml_empty()
        if ml.ml_bool(ml.ml_ne(factor, 0)):
            factor = 2
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, completeACA2D, op, tol, factor)
        pivotVals = _out_0
        pivotLoc = _out_1
        row = _out_2
        col = _out_3
        ifail2D = _out_4
        return ml.ml_return_n(_nargout, col, pivotVals, row, pivotLoc, ifail2D)

def completeACA2D(A: Any = _UNSET, tol: Any = _UNSET, factor: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pivotValue = ml.ml_empty()
        pivotElement = ml.ml_empty()
        rows = ml.ml_empty()
        cols = ml.ml_empty()
        ifail2D = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
        nx = _out_0
        ny = _out_1
        width = ml.min(nx, ny)
        pivotValue = ml.zeros(1)
        pivotElement = ml.zeros(1, 2)
        ifail2D = 1
        zRows = 0
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.reshape(A, ml.numel(A), 1)))
        infNorm = _out_0
        ind = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, chebfun3.myind2sub, ml.size(A), ind)
        row = _out_0
        col = _out_1
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(nx, ny)) and ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.max(ml.abs(ml.diag(A))), infNorm), ml.ml_neg(tol))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.diag(A)))
            infNorm = _out_0
            ind = _out_1
            row = ind
            col = ind
        scl = infNorm
        if ml.ml_bool(ml.ml_eq(scl, 0)):
            pivotValue = 0
            cols = 0
            rows = 0
            ifail2D = 0
        else:
            cols = ml.ml_set_cow(cols, ml.zeros(ml.size(A, 1), 1), ml.ML_COLON, 1)
            rows = ml.ml_set_cow(rows, ml.zeros(1, ml.size(A, 2)), 1, ml.ML_COLON)
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(infNorm, tol)) and ml.ml_bool(ml.ml_lt(zRows, ml.ml_mrdivide(width, factor))))) and ml.ml_bool(ml.ml_lt(zRows, ml.min(nx, ny))))):
            cols = ml.ml_set_cow(cols, ml.ml_get(A, ml.ML_COLON, col), ml.ML_COLON, ml.ml_add(zRows, 1))
            rows = ml.ml_set_cow(rows, ml.ml_get(A, row, ml.ML_COLON), ml.ml_add(zRows, 1), ml.ML_COLON)
            PivVal = ml.ml_get(A, row, col)
            A = ml.ml_sub(A, ml.ml_mtimes(ml.ml_get(cols, ml.ML_COLON, ml.ml_add(zRows, 1)), ml.ml_rdivide(ml.ml_get(rows, ml.ml_add(zRows, 1), ml.ML_COLON), PivVal)))
            zRows = ml.ml_add(zRows, 1)
            pivotValue = ml.ml_set_cow(pivotValue, PivVal, zRows)
            pivotElement = ml.ml_set_cow(pivotElement, ml.ml_horzcat(row, col), zRows, ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(A, ml.ML_COLON)))
            infNorm = _out_0
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, chebfun3.myind2sub, ml.size(A), ind)
            row = _out_0
            col = _out_1
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(nx, ny)) and ml.ml_bool(ml.ml_gt(ml.ml_sub(ml.max(ml.abs(ml.diag(A))), infNorm), ml.ml_neg(tol))))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.diag(A)))
                infNorm = _out_0
                ind = _out_1
                row = ind
                col = ind
        if ml.ml_bool(ml.ml_le(infNorm, tol)):
            ifail2D = 0
        if ml.ml_bool(ml.ml_ge(zRows, ml.ml_mrdivide(width, factor))):
            ifail2D = 1
        rows = ml.ml_transpose(rows)
        return ml.ml_return_n(_nargout, pivotValue, pivotElement, rows, cols, ifail2D)

def getTol3D(xx: Any = _UNSET, yy: Any = _UNSET, zz: Any = _UNSET, vals: Any = _UNSET, grid: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        relTol = ml.ml_empty()
        absTol = ml.ml_empty()
        relTol = ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(grid, ml.ml_mrdivide(4, 5))), pseudoLevel)
        vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, vals)
        m = _out_0
        n = _out_1
        p = _out_2
        df_dx = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 1), ml.diff(ml.ml_get(xx, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 1))
        df_dy = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 2), ml.diff(ml.ml_get(yy, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 2))
        df_dz = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ML_COLON), 1, 3), ml.diff(ml.ml_get(zz, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ML_COLON), 1, 3))
        gradNorms = ml.ml_horzcat(ml.max(ml.abs(ml.ml_get(df_dx, ml.ML_COLON))), ml.max(ml.abs(ml.ml_get(df_dy, ml.ML_COLON))), ml.max(ml.abs(ml.ml_get(df_dz, ml.ML_COLON))))
        if ml.ml_bool(ml.isempty(gradNorms)):
            gradNorms = 1
        domDiff = ml.ml_horzcat(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))))
        absTol = ml.ml_mtimes(ml.max(ml.max(ml.ml_times(gradNorms, domDiff)), vscale), relTol)
        return ml.ml_return_n(_nargout, relTol, absTol)

def evaluate(oper: Any = _UNSET, xx: Any = _UNSET, yy: Any = _UNSET, zz: Any = _UNSET, flag: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(flag, 1)):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isvector(xx)) and ml.ml_bool(ml.isvector(yy)))) and ml.ml_bool(ml.isvector(zz)))):
            vals = ml.zeros(ml.size(xx))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(xx, 1), 1)) and ml.ml_bool(ml.ml_gt(ml.size(xx, 2), 1)))):
                xx = ml.ml_transpose(xx)
                yy = ml.ml_transpose(yy)
                zz = ml.ml_transpose(zz)
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 1))):
                vals = ml.ml_set_cow(vals, ml.ml_get(oper, ml.ml_get(xx, ii, 1), ml.ml_get(yy, ii, 1), ml.ml_get(zz, ii, 1)), ii)
        else:
            vals = ml.zeros(ml.size(xx, 1), ml.size(yy, 2), ml.size(zz, 3))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 1))):
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(yy, 2))):
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.size(zz, 3))):
                        vals = ml.ml_set_cow(vals, ml.feval(oper, ml.ml_get(xx, ii, 1, 1), ml.ml_get(yy, 1, jj, 1), ml.ml_get(zz, 1, 1, kk)), ii, jj, kk)
    else:
        vals = ml.feval(oper, xx, yy, zz)
        if ml.ml_bool(ml.ml_ne(ml.size(vals), ml.size(xx))):
            vals = ml.ml_transpose(vals)
    return vals

def gridRefinePhase1(grid: Any = _UNSET, pref: Any = _UNSET) -> Any:
    tech = pref.tech()
    if ml.ml_bool(ml.isa(tech, 'chebtech2')):
        grid = ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(grid))), 1))), 1)
    elif ml.ml_bool(ml.isa(tech, 'trigtech')):
        grid = ml.ml_mtimes(ml.round(ml.ml_mrdivide(ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(grid))), 1))), 1), 2)), 2)
    elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
        grid = ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(grid))), 1))), 1)
    else:
        ml.error('CHEBFUN:CHEBFUN3:constructor:gridRefinePhase1:techType', 'Technology is unrecognized.')
    return grid

def gridRefinePhase2(grid: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        nesting = ml.ml_empty()
        tech = pref.tech()
        if ml.ml_bool(ml.isa(tech, 'chebtech2')):
            grid = ml.ml_sub(ml.ml_mtimes(2, grid), 1)
            nesting = ml.ml_colon(1, grid, 2)
        elif ml.ml_bool(ml.isa(tech, 'trigtech')):
            grid = ml.ml_mtimes(2, grid)
            nesting = ml.ml_colon(1, grid, 2)
        elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
            grid = ml.ml_mtimes(3, grid)
            nesting = ml.ml_colon(2, grid, 3)
        else:
            ml.error('CHEBFUN:CHEBFUN3:constructor:gridRefinePhase2:techType', 'Technology is unrecognized.')
        return ml.ml_return_n(_nargout, grid, nesting)

def dimCluster(op: Any = _UNSET, dom: Any = _UNSET, vectorize: Any = _UNSET, pref: Any = _UNSET) -> Any:
    fiberDim = ml.ml_empty()
    grid = 10
    tech = pref.tech()
    out = tech.tensorGrid(ml.ml_horzcat(grid, grid, grid), dom)
    xx = ml.ml_cell_get(out, 1)
    yy = ml.ml_cell_get(out, 2)
    zz = ml.ml_cell_get(out, 3)
    vals = evaluate(op, xx, yy, zz, vectorize)
    F1 = chebfun3.unfold(vals, 1)
    F2 = chebfun3.unfold(vals, 2)
    F3 = chebfun3.unfold(vals, 3)
    rX = ml.rank(ml.ml_transpose(F1))
    rY = ml.rank(ml.ml_transpose(F2))
    rZ = ml.rank(ml.ml_transpose(F3))
    r = ml.ml_horzcat(rX, rY, rZ)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_eq(r, ml.min(r)))
    ind = _out_1
    if ml.ml_bool(ml.ml_eq(ml.numel(ind), 1)):
        fiberDim = ind
        return fiberDim
    tol = 1e-3
    lenX = ml.length(ml.ml_dispatch('simplify', chebfun(ml.ml_get(F1, ml.ML_COLON, 1)), tol))
    lenY = ml.length(ml.ml_dispatch('simplify', chebfun(ml.ml_get(F2, ml.ML_COLON, 1)), tol))
    lenZ = ml.length(ml.ml_dispatch('simplify', chebfun(ml.ml_get(F3, ml.ML_COLON, 1)), tol))
    len_ = ml.ml_horzcat(lenX, lenY, lenZ)
    if ml.ml_bool(ml.ml_eq(ml.numel(ind), 2)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_horzcat(ml.ml_get(len_, ml.ml_get(ind, 1)), ml.ml_get(len_, ml.ml_get(ind, 2))))
        index = _out_1
        fiberDim = ml.ml_get(ind, index)
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, len_)
        fiberDim = _out_1
    return fiberDim

def happinessCheckBTD(fibersValues: Any = _UNSET, colsValues: Any = _UNSET, rowsValues: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET, tech: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        resolvedFibers = ml.ml_empty()
        resolvedSlice1 = ml.ml_empty()
        resolvedSlice2 = ml.ml_empty()
        fiber1Chebtech = ml.ml_empty()
        fiber1Data = ml.ml_empty()
        fiber2Data = ml.ml_empty()
        fiber3Data = ml.ml_empty()
        slice1Chebtech = ml.ml_empty()
        slice2Chebtech = ml.ml_empty()
        vsclFib = ml.max(ml.abs(ml.ml_get(fibersValues, ml.ML_COLON, 1)))
        vsclSli = ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(colsValues, 1), ml.ML_COLON)))
        vsclSli = ml.max(vsclSli, ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(rowsValues, 1), ml.ML_COLON))))
        fiber1Data = ml.ml_setfield(fiber1Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(5, 6)), ml.inf))
        fiber1Data = ml.ml_setfield(fiber1Data, 'vscale', vsclFib)
        fiber2Data = ml.ml_setfield(fiber2Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.inf))
        fiber2Data = ml.ml_setfield(fiber2Data, 'vscale', vsclSli)
        fiber3Data = ml.ml_setfield(fiber3Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.inf))
        fiber3Data = ml.ml_setfield(fiber3Data, 'vscale', vsclSli)
        fiber1Chebtech = tech.make(fibersValues, fiber1Data)
        fiber1Chebtech = ml.ml_setfield(fiber1Chebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(fiber1Chebtech, 'coeffs')), 2))
        resolvedFibers = ml.ml_dispatch('happinessCheck', fiber1Chebtech, ml.ml_empty(), ml.ml_getfield(fiber1Chebtech, 'coeffs'), ml.ml_empty(), pref)
        slice1Chebtech = tech.make(ml.ml_cell_get(colsValues, 1), fiber2Data)
        slice1Chebtech = ml.ml_setfield(slice1Chebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(slice1Chebtech, 'coeffs')), 2))
        resolvedSlice1 = ml.ml_dispatch('happinessCheck', slice1Chebtech, ml.ml_empty(), ml.ml_getfield(slice1Chebtech, 'coeffs'), ml.ml_empty(), pref)
        slice2Chebtech = tech.make(ml.ml_cell_get(rowsValues, 1), fiber3Data)
        slice2Chebtech = ml.ml_setfield(slice2Chebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(slice2Chebtech, 'coeffs')), 2))
        resolvedSlice2 = ml.ml_dispatch('happinessCheck', slice2Chebtech, ml.ml_empty(), ml.ml_getfield(slice2Chebtech, 'coeffs'), ml.ml_empty(), pref)
        return ml.ml_return_n(_nargout, resolvedFibers, resolvedSlice1, resolvedSlice2)

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        pref = ml.ml_empty()
        fiberDim = ml.ml_empty()
        vectorize = ml.ml_empty()
        isEqui = ml.ml_empty()
        fixedRank = ml.ml_empty()
        vectorize = 0
        isEqui = 0
        isCoeffs = 0
        fixedRank = 0
        pref = chebfunpref()
        fiberDim = ml.ml_empty()
        dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        isPref = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.isa(p, 'chebfunpref')), "@(p)isa(p,'chebfunpref')"), varargin))
        if ml.ml_bool(ml.any(isPref)):
            pref = ml.ml_cell_get(varargin, isPref)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isPref)
        if ml.ml_bool(ml.isa(op, 'char')):
            op = str2op(op)
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
            if ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, k), ml.ml_cell(('trig', 'periodic'))))):
                pref = ml.ml_setfield(pref, 'tech', trigtech)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'eps')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'cheb3Prefs'), 'chebfun3eps', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                pref = ml.ml_setfield(pref, 'cheb3Prefs', _nested_tmp)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'rank')):
                fixedRank = ml.ml_cell_get(varargin, ml.ml_add(k, 1))
            elif ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, k))):
                if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_cell_get(varargin, k)), 6)):
                    dom = ml.ml_cell_get(varargin, k)
                elif ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_cell_get(varargin, k)), 3)):
                    if ml.ml_bool((ml.ml_bool(ml.ml_gt(k, 1)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, ml.ml_sub(k, 1)), 'rank')))):
                        continue
                    else:
                        len_ = ml.ml_cell_get(varargin, k)
                        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, ml.ml_get(len_, 1), ml.ml_get(len_, 2), ml.ml_get(len_, 3), dom)
                        xx = _out_0
                        yy = _out_1
                        zz = _out_2
                        op = ml.ml_get(op, xx, yy, zz)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), ml.ml_cell(('fiberDim',)))):
                fiberDim = ml.ml_cell_get(varargin, ml.ml_add(k, 1))
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, k), ml.ml_cell(('vectorize', 'vectorise'))))):
                vectorize = ml.true
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'coeffs')):
                isCoeffs = 1
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'equi')):
                isEqui = 1
        if ml.ml_bool(isCoeffs):
            op = chebfun3.coeffs2vals(op)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(vectorize)) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, vectorCheck, op, dom)
            vectorize = _out_0
            op = _out_1
        return ml.ml_return_n(_nargout, op, dom, pref, fiberDim, vectorize, isEqui, fixedRank)

def vectorCheck(op: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vectorize = ml.ml_empty()
        vectorize = ml.false
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(3, 4)), ml.ml_get(dom, ml.ml_colon(5, 6)))
        xx = _out_0
        yy = _out_1
        zz = _out_2
        try:
            A = ml.feval(op, xx, yy, zz)
        except Exception:
            throwVectorWarning()
            vectorize = ml.true
            return ml.ml_return_n(_nargout, vectorize, op)
        A = ml.feval(op, xx, yy, zz)
        if ml.ml_bool(ml.any(ml.isinf(ml.ml_get(A, ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBFUN3:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(A, ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBFUN3:constructor:nan', 'Function returned NaN when evaluated')
        if ml.ml_bool(ml.isscalar(A)):
            op = (lambda op=op: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_get(op, x, y, z), ml.ml_mtimes(0, x)), ml.ml_mtimes(0, y)), ml.ml_mtimes(0, z))), '@(x,y,z)op(x,y,z)+0*x+0*y+0*z'))()
        return ml.ml_return_n(_nargout, vectorize, op)

def throwVectorWarning() -> Any:
    ml.warning('CHEBFUN:CHEBFUN3:constructor:vectorize', ml.ml_horzcat('Function did not correctly evaluate on an array.\\n', "Turning on the 'vectorize' flag. Did you intend this?\\n", "Use the 'vectorize' flag in the CHEBFUN3 constructor\\n", 'call to avoid this warning message.'))
    return None

def str2op(op: Any = _UNSET) -> Any:
    vars = ml.symvar(op)
    numVars = ml.numel(vars)
    if ml.ml_bool(ml.ml_eq(numVars, 0)):
        op = (lambda op=op: ml.ml_anon((lambda x, y, z: ml.eval(op)), '@(x,y,z)eval(op)'))()
    elif ml.ml_bool(ml.ml_eq(numVars, 1)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ', myVarBeta, myVarGamma)', op))
    elif ml.ml_bool(ml.ml_eq(numVars, 2)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ',', ml.ml_cell_get(vars, 2), ', myVarGamma)', op))
    elif ml.ml_bool(ml.ml_eq(numVars, 3)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ',', ml.ml_cell_get(vars, 2), ',', ml.ml_cell_get(vars, 3), ')', op))
    else:
        ml.error('CHEBFUN:CHEBFUN3:constructor:str2op:depvars', 'Too many independent variables in string input.')
    return op

def fixTheRank(f: Any = _UNSET, fixedRank: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    tempCore = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(ml.any(fixedRank), 0)):
        ml.error('CHEBFUN:CHEBFUN3:constructor:fixTheRank:negative', 'Ranks should all be nonnegative.')
    elif ml.ml_bool(ml.all(fixedRank)):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
        r1 = _out_0
        r2 = _out_1
        r3 = _out_2
        t1 = ml.ml_get(fixedRank, 1)
        t2 = ml.ml_get(fixedRank, 2)
        t3 = ml.ml_get(fixedRank, 3)
        if ml.ml_bool(ml.ml_gt(r1, t1)):
            f = ml.ml_setfield(f, 'cols', ml.ml_get(ml.ml_getfield(f, 'cols', False), ml.ML_COLON, ml.ml_colon(1, t1)))
            f = ml.ml_setfield(f, 'core', ml.ml_get(ml.ml_getfield(f, 'core', False), ml.ml_colon(1, t1), ml.ML_COLON, ml.ML_COLON))
            r1 = t1
        elif ml.ml_bool(ml.ml_lt(r1, t1)):
            zCols = chebfun(0, ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'domain'))
            for jj in ml.ml_iter(ml.ml_colon(r1, ml.ml_sub(t1, 1))):
                f = ml.ml_setfield(f, 'cols', ml.ml_horzcat(ml.ml_getfield(f, 'cols'), zCols))
            tempCore = ml.zeros(t1, r2, r3)
            tempCore = ml.ml_set_cow(tempCore, ml.ml_getfield(f, 'core'), ml.ml_colon(1, r1), ml.ML_COLON, ml.ML_COLON)
            f = ml.ml_setfield(f, 'core', tempCore)
            r1 = t1
        if ml.ml_bool(ml.ml_gt(r2, t2)):
            f = ml.ml_setfield(f, 'rows', ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, ml.ml_colon(1, t2)))
            f = ml.ml_setfield(f, 'core', ml.ml_get(ml.ml_getfield(f, 'core', False), ml.ML_COLON, ml.ml_colon(1, t2), ml.ML_COLON))
            r2 = t2
        elif ml.ml_bool(ml.ml_lt(r2, t2)):
            zRows = chebfun(0, ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'domain'))
            for jj in ml.ml_iter(ml.ml_colon(r2, ml.ml_sub(t2, 1))):
                f = ml.ml_setfield(f, 'rows', ml.ml_horzcat(ml.ml_getfield(f, 'rows'), zRows))
            tempCore = ml.zeros(r1, t2, r3)
            tempCore = ml.ml_set_cow(tempCore, ml.ml_getfield(f, 'core'), ml.ML_COLON, ml.ml_colon(1, r2), ml.ML_COLON)
            f = ml.ml_setfield(f, 'core', tempCore)
            r2 = t2
        if ml.ml_bool(ml.ml_gt(r3, t3)):
            f = ml.ml_setfield(f, 'tubes', ml.ml_get(ml.ml_getfield(f, 'tubes', False), ml.ML_COLON, ml.ml_colon(1, t3)))
            f = ml.ml_setfield(f, 'core', ml.ml_get(ml.ml_getfield(f, 'core', False), ml.ML_COLON, ml.ML_COLON, ml.ml_colon(1, t3)))
        elif ml.ml_bool(ml.ml_lt(r3, t3)):
            zTubes = chebfun(0, ml.ml_getfield(ml.ml_getfield(f, 'tubes'), 'domain'))
            for jj in ml.ml_iter(ml.ml_colon(r3, ml.ml_sub(t3, 1))):
                f = ml.ml_setfield(f, 'tubes', ml.ml_horzcat(ml.ml_getfield(f, 'tubes'), zTubes))
            tempCore = ml.zeros(r1, r2, t3)
            tempCore = ml.ml_set_cow(tempCore, ml.ml_getfield(f, 'core'), ml.ML_COLON, ml.ML_COLON, ml.ml_colon(1, r3))
            f = ml.ml_setfield(f, 'core', tempCore)
    return f

def constructFromDouble(op: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET, isEqui: Any = _UNSET) -> Any:
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    f = ml.ml_empty()
    diagValues2D = ml.ml_empty()
    pseudoLevel = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
    tech = pref.tech()
    f = chebfun3()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(isEqui)) and ml.ml_bool(ml.ml_eq(ml.numel(op), 1)))):
        f = ml.ml_dispatch('constructor', f, (lambda op=op: ml.ml_anon((lambda x, y, z: ml.ml_add(op, ml.ml_mtimes(0, x))), '@(x,y,z)op+0*x'))(), dom)
        return f
    if ml.ml_bool(ml.ml_not(isEqui)):
        m = ml.size(op, 1)
        n = ml.size(op, 2)
        p = ml.size(op, 3)
        out = tech.tensorGrid(ml.ml_horzcat(m, n, p), dom)
        xx = ml.ml_cell_get(out, 1)
        yy = ml.ml_cell_get(out, 2)
        zz = ml.ml_cell_get(out, 3)
    else:
        x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.size(op, 1))
        y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.size(op, 2))
        z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), ml.size(op, 3))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
        xx = _out_0
        yy = _out_1
        zz = _out_2
    _out_0, _out_1 = ml.ml_call_nargout(2, getTol3D, xx, yy, zz, op, ml.max(ml.size(op)), dom, pseudoLevel)
    relTol = _out_0
    absTol = _out_1
    pref = ml.ml_setfield(pref, 'chebfuneps', relTol)
    factor = 0
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, completeACA3D, op, absTol, factor, dom, pref)
    colsValues = _out_0
    rowsValues = _out_1
    pivotVals2D = _out_2
    tubesValues = _out_4
    pivotVals3D = _out_5
    sepRank = ml.numel(pivotVals3D)
    diagValues2D = ml.cell(sepRank, 1)
    for k in ml.ml_iter(ml.ml_colon(1, sepRank)):
        diagValues2D = ml.ml_cell_set(diagValues2D, ml.diag(ml.ml_rdivide(1, ml.ml_cell_get(pivotVals2D, k))), k)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, btd2tucker, colsValues, rowsValues, diagValues2D, pivotVals3D, absTol)
    core = _out_0
    colsValues = _out_1
    rowsValues = _out_2
    if ml.ml_bool(ml.ml_not(isEqui)):
        f = ml.ml_setfield(f, 'cols', chebfun(colsValues, ml.ml_get(dom, ml.ml_colon(1, 2)), pref))
        f = ml.ml_setfield(f, 'rows', chebfun(rowsValues, ml.ml_get(dom, ml.ml_colon(3, 4)), pref))
        f = ml.ml_setfield(f, 'tubes', chebfun(tubesValues, ml.ml_get(dom, ml.ml_colon(5, 6)), pref))
    else:
        f = ml.ml_setfield(f, 'cols', chebfun(colsValues, ml.ml_get(dom, ml.ml_colon(1, 2)), 'equi', pref))
        f = ml.ml_setfield(f, 'rows', chebfun(rowsValues, ml.ml_get(dom, ml.ml_colon(3, 4)), 'equi', pref))
        f = ml.ml_setfield(f, 'tubes', chebfun(tubesValues, ml.ml_get(dom, ml.ml_colon(5, 6)), 'equi', pref))
    f = ml.ml_setfield(f, 'core', core)
    f = ml.ml_setfield(f, 'domain', dom)
    return f
    return f

def completeACA3D(A: Any = _UNSET, tol: Any = _UNSET, factor: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        colsBtd = ml.ml_empty()
        rowsBtd = ml.ml_empty()
        pivotValues2D = ml.ml_empty()
        pivotIndices2D = ml.ml_empty()
        fibers = ml.ml_empty()
        pivotValues3D = ml.ml_empty()
        pivotIndices3D = ml.ml_empty()
        ifail3D = ml.ml_empty()
        ifail2D = ml.ml_empty()
        slices = ml.ml_empty()
        pseudoLevel = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
        tech = pref.tech()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, A)
        n1 = _out_0
        n2 = _out_1
        n3 = _out_2
        width = ml.min(n3, ml.ml_mtimes(n1, n2))
        pivotValues3D = ml.zeros(1)
        pivotIndices3D = ml.zeros(1, 3)
        ifail3D = 1
        ifail2D = 1
        globalTol = ml.ml_empty()
        sliceDim = ml.ml_horzcat(1, 2)
        iter = 0
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.reshape(A, ml.numel(A), 1)))
        infNorm = _out_0
        ind = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ind2sub, ml.size(A), ind)
        col = _out_0
        row = _out_1
        tube = _out_2
        scl = infNorm
        if ml.ml_bool(ml.ml_eq(scl, 0)):
            pivotValues3D = 0
            fibers = 0
            colsBtd = ml.ml_cell_set(colsBtd, 0, 1)
            rowsBtd = ml.ml_cell_set(rowsBtd, 0, 1)
            pivotValues2D = 0
            pivotIndices2D = ml.ml_horzcat(0, 0)
            ifail3D = 0
            ifail2D = 0
        else:
            fibers = ml.ml_set_cow(fibers, ml.zeros(ml.size(A, 3), 1), ml.ML_COLON, 1)
            colsBtd = ml.ml_cell_set(colsBtd, ml.zeros(ml.size(A, ml.ml_get(sliceDim, 1)), 1), 1)
            rowsBtd = ml.ml_cell_set(rowsBtd, ml.zeros(ml.size(A, ml.ml_get(sliceDim, 2)), 1), 1)
            pivotValues2D = ml.ml_cell_set(pivotValues2D, 0, 1)
            pivotIndices2D = ml.ml_cell_set(pivotIndices2D, ml.ml_horzcat(0, 0), 1)
            slices = ml.ml_set_cow(slices, ml.zeros(ml.size(A, ml.ml_get(sliceDim, 1)), ml.size(A, ml.ml_get(sliceDim, 2)), 1), ml.ML_COLON, ml.ML_COLON, 1)
        dom2D = ml.ml_get(dom, ml.ml_colon(1, 4))
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(infNorm, tol)) and ml.ml_bool(ml.ml_lt(iter, ml.ml_mrdivide(width, factor))))) and ml.ml_bool(ml.ml_lt(iter, width)))):
            fibers = ml.ml_set_cow(fibers, ml.ml_get(A, col, row, ml.ML_COLON), ml.ML_COLON, ml.ml_add(iter, 1))
            slices = ml.ml_set_cow(slices, ml.ml_get(A, ml.ML_COLON, ml.ML_COLON, tube), ml.ML_COLON, ml.ML_COLON, ml.ml_add(iter, 1))
            PivVal3D = ml.ml_get(A, col, row, tube)
            if ml.ml_bool(ml.ml_eq(iter, 0)):
                out = tech.tensorGrid(ml.ml_horzcat(n1, n2), dom2D)
                xx2D = ml.ml_cell_get(out, 1)
                yy2D = ml.ml_cell_get(out, 2)
                globalTol = GetTol2D(xx2D, yy2D, ml.ml_get(slices, ml.ML_COLON, ml.ML_COLON, 1), dom2D, pseudoLevel)
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, chebfun2ACA, ml.ml_get(slices, ml.ML_COLON, ml.ML_COLON, ml.ml_add(iter, 1)), globalTol, factor)
            colsBtd = ml.ml_cell_set(colsBtd, _out_0, ml.ml_add(iter, 1))
            pivotValues2D = ml.ml_cell_set(pivotValues2D, _out_1, ml.ml_add(iter, 1))
            rowsBtd = ml.ml_cell_set(rowsBtd, _out_2, ml.ml_add(iter, 1))
            pivotIndices2D = ml.ml_cell_set(pivotIndices2D, _out_3, ml.ml_add(iter, 1))
            ifail2DIter = _out_4
            if ml.ml_bool(ml.ml_eq(iter, 0)):
                ifail2D = ifail2DIter
            A = ml.ml_sub(A, chebfun3.outerProd(ml.ml_mtimes(ml.ml_mtimes(ml.ml_cell_get(colsBtd, ml.ml_add(iter, 1)), ml.diag(ml.ml_rdivide(1, ml.ml_cell_get(pivotValues2D, ml.ml_add(iter, 1))))), ml.ml_transpose(ml.ml_cell_get(rowsBtd, ml.ml_add(iter, 1)))), ml.ml_rdivide(ml.ml_get(fibers, ml.ML_COLON, ml.ml_add(iter, 1)), PivVal3D)))
            iter = ml.ml_add(iter, 1)
            pivotValues3D = ml.ml_set_cow(pivotValues3D, PivVal3D, iter)
            pivotIndices3D = ml.ml_set_cow(pivotIndices3D, ml.ml_horzcat(col, row, tube), iter, ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(A, ml.ML_COLON)))
            infNorm = _out_0
            ind = _out_1
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ind2sub, ml.size(A), ind)
            col = _out_0
            row = _out_1
            tube = _out_2
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(iter, 0)) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(pivotValues2D, iter), 0))))):
            colsBtd = ml.ml_get(colsBtd, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            rowsBtd = ml.ml_get(rowsBtd, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            pivotValues2D = ml.ml_get(pivotValues2D, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            pivotIndices2D = ml.ml_get(pivotIndices2D, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            fibers = ml.ml_get(fibers, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            pivotValues3D = ml.ml_get(pivotValues3D, ml.ml_colon(1, ml.ml_sub(iter, 1)))
            pivotIndices3D = ml.ml_get(pivotIndices3D, ml.ml_colon(1, ml.ml_sub(iter, 1)), ml.ML_COLON)
            infNorm = 0
        if ml.ml_bool(ml.ml_le(infNorm, tol)):
            ifail3D = 0
            if ml.ml_bool(ml.ml_eq(iter, 0)):
                ifail2D = 0
        if ml.ml_bool(ml.ml_gt(iter, ml.ml_mrdivide(width, factor))):
            ifail3D = 1
        return ml.ml_return_n(_nargout, colsBtd, rowsBtd, pivotValues2D, pivotIndices2D, fibers, pivotValues3D, pivotIndices3D, ifail3D, ifail2D)

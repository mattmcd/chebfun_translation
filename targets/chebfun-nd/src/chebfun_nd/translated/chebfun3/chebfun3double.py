"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebfun3double.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfun3double(f: Any = _UNSET, op: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET, isEqui: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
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

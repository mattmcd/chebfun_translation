"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(g: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (g, op) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if g is not _UNSET:
        g = ml.ml_copy(g)
    pref = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        return g
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, parseInputs, op, *(varargin[0] if varargin else ()))
    op = _out_0
    dom = _out_1
    pref = _out_2
    fixedRank = _out_3
    vectorize = _out_4
    if ml.ml_bool(ml.isa(op, 'spherefun')):
        g = op
        g = fixTheRank(g, fixedRank)
        return g
    tech = trigtech()
    tpref = ml.ml_getfield(tech, 'techPref')
    minSample = 4
    maxSample = ml.ml_getfield(tpref, 'maxLength')
    cheb2Prefs = ml.ml_getfield(pref, 'cheb2Prefs')
    sampleTest = ml.ml_getfield(cheb2Prefs, 'sampleTest')
    maxRank = ml.ml_getfield(cheb2Prefs, 'maxRank')
    pseudoLevel = ml.ml_getfield(cheb2Prefs, 'chebfun2eps')
    alpha = 100
    if ml.ml_bool(ml.isa(op, 'char')):
        op = str2op(op)
    if ml.ml_bool(ml.isa(op, 'double')):
        g = constructFromDouble(op, dom, alpha, pref)
        g = fixTheRank(g, fixedRank)
        return g
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(3, 4)))
    ll = _out_0
    tt = _out_1
    if ml.ml_bool((ml.ml_bool(ml.ml_not(vectorize)) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_get(op, ll, tt)), 1)))):
        op1 = op
        op = (lambda op1=op1: ml.ml_anon((lambda ll, tt: ml.ml_add(ml.ml_get(op1, ll, tt), ml.ml_mtimes(0, ll))), '@(ll,tt)op1(ll,tt)+0*ll'))()
    factor = 8
    isHappy = 0
    failure = 0
    while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
        grid = minSample
        happyRank = 0
        strike = 1
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(happyRank)) and ml.ml_bool(ml.ml_not(failure)))) and ml.ml_bool(ml.ml_lt(strike, 3)))):
            grid = ml.ml_mtimes(2, grid)
            _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, grid, grid, dom)
            x = _out_0
            y = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
            xx = _out_0
            yy = _out_1
            F = evaluate(op, xx, yy, vectorize)
            if ml.ml_bool(ml.ml_not(ml.isreal(F))):
                ml.warning('SPHEREFUN:CONSTRUCTOR:COMPLEX', ml.ml_horzcat('Only real-valued spherefuns are supported. The ', 'imaginary part is being set to zero now.'))
                F = ml.real(F)
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol, F, ml.ml_mrdivide(ml.pi, grid), ml.ml_mrdivide(ml.pi, grid), dom, pseudoLevel)
            tol = _out_0
            vscale = _out_1
            pref = ml.ml_setfield(pref, 'chebfuneps', tol)
            if ml.ml_bool(ml.isinf(vscale)):
                ml.error('CHEBFUN:SPHEREFUN:constructor:inf', 'Function returned INF when evaluated')
            elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(F, ml.ML_COLON)))):
                ml.error('CHEBFUN:SPHEREFUN:constructor:nan', 'Function returned NaN when evaluated')
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, PhaseOne, F, tol, alpha, factor)
            pivotIndices = _out_0
            pivotArray = _out_1
            removePoles = _out_2
            happyRank = _out_3
            if ml.ml_bool(ml.ml_gt(grid, ml.ml_mtimes(factor, ml.ml_sub(maxRank, 1)))):
                ml.warning('SPHEREFUN:CONSTRUCTOR:MAXRANK', 'Unresolved with maximum rank.')
                failure = 1
            if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_get(pivotArray, 1, ml.ML_COLON))), ml.ml_mtimes(1e4, tol))):
                strike = ml.ml_add(strike, 1)
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, PhaseTwo, op, pivotIndices, pivotArray, grid, dom, vscale, maxSample, removePoles, vectorize, pref)
        cols = _out_0
        pivots = _out_1
        rows = _out_2
        pivotLocations = _out_3
        idxPlus = _out_4
        idxMinus = _out_5
        isHappy = _out_6
        failure = _out_7
        g = ml.ml_setfield(g, 'cols', chebfun(cols, ml.ml_sub(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.ml_horzcat(ml.pi, 0)), 'trig', pref))
        g = ml.ml_setfield(g, 'rows', chebfun(rows, ml.ml_get(dom, ml.ml_colon(1, 2)), 'trig', pref))
        if ml.ml_bool(ml.ml_eq(ml.all(pivots), 0)):
            pivots = ml.inf
        g = ml.ml_setfield(g, 'pivotValues', pivots)
        g = ml.ml_setfield(g, 'domain', dom)
        g = ml.ml_setfield(g, 'idxPlus', idxPlus)
        g = ml.ml_setfield(g, 'idxMinus', idxMinus)
        g = ml.ml_setfield(g, 'nonZeroPoles', removePoles)
        g = ml.ml_setfield(g, 'pivotLocations', adjustPivotLocations(pivotLocations, pivotArray))
        if ml.ml_bool(sampleTest):
            sampleOP = (lambda op=op, vectorize=vectorize: ml.ml_anon((lambda lam, th: evaluate(op, lam, th, vectorize)), '@(lam,th)evaluate(op,lam,th,vectorize)'))()
            pass_ = g.sampleTest(sampleOP, tol, vectorize)
            if ml.ml_bool(ml.ml_not(pass_)):
                minSample = ml.ml_mtimes(2, minSample)
                isHappy = 0
    g = ml.ml_dispatch('simplify', g, ml.ml_getfield(pref, 'chebfuneps'))
    g = fixTheRank(g, fixedRank)
    g = ml.ml_dispatch('projectOntoBMCI', g)
    return g

def constructFromDouble(op: Any = _UNSET, dom: Any = _UNSET, alpha: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    g = ml.ml_empty()
    g = spherefun()
    if ml.ml_bool(ml.ml_not(ml.isreal(op))):
        ml.warning('SPHEREFUN:CONSTRUCTOR:COMPLEX', ml.ml_horzcat('Only real-valued spherefuns are supported. The ', 'imaginary part is being set to zero now.'))
        op = ml.real(op)
    if ml.ml_bool(ml.ml_eq(ml.numel(op), 1)):
        g = ml.ml_dispatch('constructor', g, (lambda op=op: ml.ml_anon((lambda lam, th: ml.ml_add(op, ml.ml_mtimes(0, lam))), '@(lam,th)op+0*lam'))(), dom)
        return g
    F = op
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, F)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_ne(ml.mod(m, 2), 0)):
        ml.error('SPHEREFUN:CONSTRUCTOR:VALUES', 'When constructing from values the number of columns must be even.')
    tol = getTol(F, ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), m), ml.ml_mrdivide(ml.pi, ml.ml_sub(n, 1)), dom, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    pref = ml.ml_setfield(pref, 'chebfuneps', tol)
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, PhaseOne, F, tol, alpha, 0)
    pivotIndices = _out_0
    pivotArray = _out_1
    removePoles = _out_2
    unused = _out_3
    cols = _out_4
    pivots = _out_5
    rows = _out_6
    idxPlus = _out_7
    idxMinus = _out_8
    _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, n, m, dom)
    x = _out_0
    y = _out_1
    pivotLocations = ml.ml_horzcat(ml.ml_get(x, ml.ml_get(pivotIndices, ml.ML_COLON, 2)), ml.ml_get(y, ml.ml_get(pivotIndices, ml.ML_COLON, 1)))
    g = ml.ml_setfield(g, 'cols', chebfun(cols, ml.ml_sub(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.ml_horzcat(ml.pi, 0)), 'trig', pref))
    g = ml.ml_setfield(g, 'rows', chebfun(rows, ml.ml_get(dom, ml.ml_colon(1, 2)), 'trig', pref))
    if ml.ml_bool(ml.ml_eq(ml.all(pivots), 0)):
        pivots = ml.inf
    g = ml.ml_setfield(g, 'pivotValues', pivots)
    g = ml.ml_setfield(g, 'domain', dom)
    g = ml.ml_setfield(g, 'idxPlus', idxPlus)
    g = ml.ml_setfield(g, 'idxMinus', idxMinus)
    g = ml.ml_setfield(g, 'nonZeroPoles', removePoles)
    g = ml.ml_setfield(g, 'pivotLocations', adjustPivotLocations(pivotLocations, pivotArray))
    g = ml.ml_dispatch('projectOntoBMCI', g)
    return g

def PhaseOne(F: Any = _UNSET, tol: Any = _UNSET, alpha: Any = _UNSET, factor: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pivotIndices = ml.ml_empty()
        pivotArray = ml.ml_empty()
        removePole = ml.ml_empty()
        isHappy = ml.ml_empty()
        cols = ml.ml_empty()
        pivots = ml.ml_empty()
        rows = ml.ml_empty()
        idxPlus = ml.ml_empty()
        idxMinus = ml.ml_empty()
        colsMinus = ml.ml_empty()
        colsPlus = ml.ml_empty()
        rowsMinus = ml.ml_empty()
        rowsPlus = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, F)
        m = _out_0
        n = _out_1
        minSize = ml.min(ml.ml_sub(ml.ml_mtimes(2, m), 2), n)
        width = ml.ml_mrdivide(minSize, factor)
        pivotIndices = ml.ml_empty()
        pivotArray = ml.ml_empty()
        isHappy = 0
        if ml.ml_bool(ml.ml_le(m, 1)):
            ml.error('CHEBFUN:SPHEREFUN:constructor:poleSamples', ml.ml_horzcat('Matrix of function samples contains < 2 rows. ', 'This is not enough information to reconstruct the function. ', 'Please increase samples in the latitudinal direction.'))
        if ml.ml_bool(ml.ml_eq(m, 2)):
            cols = ml.ml_get(F, ml.ML_COLON, 1)
            rows = ml.ones(n, 1)
            idxPlus = 1
            idxMinus = ml.ml_empty()
            pivotArray = ml.ml_horzcat(1, 0)
            pivotIndices = ml.ml_horzcat(1, 1)
            removePole = ml.true
            pivots = 1
            isHappy = 1
            return ml.ml_return_n(_nargout, pivotIndices, pivotArray, removePole, isHappy, cols, pivots, rows, idxPlus, idxMinus)
        C = ml.ml_get(F, ml.ML_COLON, ml.ml_colon(1, ml.ml_mrdivide(n, 2)))
        B = ml.ml_get(F, ml.ML_COLON, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n))
        Fp = ml.ml_mtimes(0.5, ml.ml_add(B, C))
        Fm = ml.ml_mtimes(0.5, ml.ml_sub(B, C))
        pole1 = checkPole(ml.ml_get(Fp, 1, ml.ML_COLON), tol)
        pole2 = checkPole(ml.ml_get(Fp, m, ml.ML_COLON), tol)
        colsPlus = ml.ml_empty()
        rowsPlus = ml.ml_empty()
        kplus = 0
        idxPlus = ml.ml_empty()
        colsMinus = ml.ml_empty()
        rowsMinus = ml.ml_empty()
        kminus = 0
        idxMinus = ml.ml_empty()
        rankCount = 0
        removePole = ml.false
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(pole1), tol)) or ml.ml_bool(ml.ml_gt(ml.abs(pole2), tol)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.max(ml.abs(Fp), ml.ml_empty(), 1))
            rowVal = _out_0
            poleCol = _out_1
            rowPole = ml.ml_mtimes(rowVal, ml.ones(1, ml.ml_mrdivide(n, 2)))
            colPole = ml.ml_get(Fp, ml.ML_COLON, poleCol)
            Fp = ml.ml_sub(Fp, ml.ml_mtimes(colPole, ml.ml_mrdivide(rowPole, rowVal)))
            removePole = ml.true
            rankCount = ml.ml_add(rankCount, 1)
        if ml.ml_bool(ml.ml_le(m, 1)):
            ml.error('CHEBFUN:SPHEREFUN:constructor:poleSamples', ml.ml_horzcat('Matrix of function samples contains < 2 rows. ', 'This is not enough information to reconstruct the function. ', 'Please increase samples in the latitudinal direction.'))
        Fp = ml.ml_get(Fp, ml.ml_colon(2, ml.ml_sub(m, 1)), ml.ML_COLON)
        Fm = ml.ml_get(Fm, ml.ml_colon(2, ml.ml_sub(m, 1)), ml.ML_COLON)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fp, ml.ML_COLON)))
        maxp = _out_0
        idxp = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fm, ml.ML_COLON)))
        maxm = _out_0
        idxm = _out_1
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(maxp, 0)) and ml.ml_bool(ml.ml_eq(maxm, 0)))) and ml.ml_bool(ml.ml_not(removePole)))):
            cols = ml.zeros(m, 1)
            rows = ml.zeros(n, 1)
            idxPlus = 1
            idxMinus = ml.ml_empty()
            pivotArray = ml.ml_horzcat(0, 0)
            pivotIndices = ml.ml_horzcat(1, 1)
            pivots = ml.inf
            isHappy = 1
            return ml.ml_return_n(_nargout, pivotIndices, pivotArray, removePole, isHappy, cols, pivots, rows, idxPlus, idxMinus)
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.max(maxp, maxm), tol)) and ml.ml_bool(ml.ml_lt(rankCount, width)))) and ml.ml_bool(ml.ml_lt(rankCount, minSize)))):
            if ml.ml_bool(ml.ml_ge(maxp, maxm)):
                idx = idxp
            else:
                idx = idxm
            _out_0, _out_1 = ml.ml_call_nargout(2, myind2sub, ml.ml_horzcat(ml.ml_sub(m, 2), ml.ml_mrdivide(n, 2)), idx)
            j = _out_0
            k = _out_1
            evp = ml.ml_get(Fp, j, k)
            absevp = ml.abs(evp)
            evm = ml.ml_get(Fm, j, k)
            absevm = ml.abs(evm)
            pivotIndices = ml.ml_vertcat(pivotIndices, ml.ml_horzcat(j, k))
            if ml.ml_bool(ml.ml_le(ml.max(absevp, absevm), ml.ml_mtimes(alpha, ml.min(absevp, absevm)))):
                kplus = ml.ml_add(kplus, 1)
                colsPlus = ml.ml_set_cow(colsPlus, ml.ml_get(Fp, ml.ML_COLON, k), ml.ML_COLON, kplus)
                rowsPlus = ml.ml_set_cow(rowsPlus, ml.ml_get(Fp, j, ml.ML_COLON), kplus, ml.ML_COLON)
                Fp = ml.ml_sub(Fp, ml.ml_mtimes(ml.ml_get(colsPlus, ml.ML_COLON, kplus), ml.ml_mtimes(ml.ml_get(rowsPlus, kplus, ml.ML_COLON), ml.ml_mrdivide(1, evp))))
                kminus = ml.ml_add(kminus, 1)
                colsMinus = ml.ml_set_cow(colsMinus, ml.ml_get(Fm, ml.ML_COLON, k), ml.ML_COLON, kminus)
                rowsMinus = ml.ml_set_cow(rowsMinus, ml.ml_get(Fm, j, ml.ML_COLON), kminus, ml.ML_COLON)
                Fm = ml.ml_sub(Fm, ml.ml_mtimes(ml.ml_get(colsMinus, ml.ML_COLON, kminus), ml.ml_mtimes(ml.ml_get(rowsMinus, kminus, ml.ML_COLON), ml.ml_mrdivide(1, evm))))
                rankCount = ml.ml_add(rankCount, 1)
                if ml.ml_bool(ml.ml_ge(absevp, absevm)):
                    idxPlus = ml.ml_set_cow(idxPlus, rankCount, kplus)
                    rankCount = ml.ml_add(rankCount, 1)
                    idxMinus = ml.ml_set_cow(idxMinus, rankCount, kminus)
                else:
                    idxMinus = ml.ml_set_cow(idxMinus, rankCount, kminus)
                    rankCount = ml.ml_add(rankCount, 1)
                    idxPlus = ml.ml_set_cow(idxPlus, rankCount, kplus)
                pivotArray = ml.ml_vertcat(pivotArray, ml.ml_horzcat(evp, evm))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fp, ml.ML_COLON)))
                maxp = _out_0
                idxp = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fm, ml.ML_COLON)))
                maxm = _out_0
                idxm = _out_1
            else:
                if ml.ml_bool(ml.ml_gt(absevp, absevm)):
                    kplus = ml.ml_add(kplus, 1)
                    rankCount = ml.ml_add(rankCount, 1)
                    colsPlus = ml.ml_set_cow(colsPlus, ml.ml_get(Fp, ml.ML_COLON, k), ml.ML_COLON, kplus)
                    rowsPlus = ml.ml_set_cow(rowsPlus, ml.ml_get(Fp, j, ml.ML_COLON), kplus, ml.ML_COLON)
                    Fp = ml.ml_sub(Fp, ml.ml_mtimes(ml.ml_get(colsPlus, ml.ML_COLON, kplus), ml.ml_mtimes(ml.ml_get(rowsPlus, kplus, ml.ML_COLON), ml.ml_mrdivide(1, evp))))
                    idxPlus = ml.ml_set_cow(idxPlus, rankCount, kplus)
                    evm = 0
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fp, ml.ML_COLON)))
                    maxp = _out_0
                    idxp = _out_1
                else:
                    kminus = ml.ml_add(kminus, 1)
                    rankCount = ml.ml_add(rankCount, 1)
                    colsMinus = ml.ml_set_cow(colsMinus, ml.ml_get(Fm, ml.ML_COLON, k), ml.ML_COLON, kminus)
                    rowsMinus = ml.ml_set_cow(rowsMinus, ml.ml_get(Fm, j, ml.ML_COLON), kminus, ml.ML_COLON)
                    Fm = ml.ml_sub(Fm, ml.ml_mtimes(ml.ml_get(colsMinus, ml.ML_COLON, kminus), ml.ml_mtimes(ml.ml_get(rowsMinus, kminus, ml.ML_COLON), ml.ml_mrdivide(1, evm))))
                    idxMinus = ml.ml_set_cow(idxMinus, rankCount, kminus)
                    evp = 0
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(Fm, ml.ML_COLON)))
                    maxm = _out_0
                    idxm = _out_1
                pivotArray = ml.ml_vertcat(pivotArray, ml.ml_horzcat(evp, evm))
        if ml.ml_bool(ml.ml_le(ml.max(maxp, maxm), tol)):
            isHappy = 1
        if ml.ml_bool(ml.ml_ge(rankCount, width)):
            isHappy = 0
        if ml.ml_bool(ml.ml_gt(_nargout, 4)):
            cols = ml.zeros(ml.ml_sub(ml.ml_mtimes(2, m), 2), rankCount)
            rows = ml.zeros(n, rankCount)
            pivots = ml.zeros(rankCount, 1)
            if ml.ml_bool(ml.ml_ne(kplus, 0)):
                cols = ml.ml_set_cow(cols, colsPlus, ml.ml_colon(ml.ml_add(m, 1), ml.ml_sub(ml.ml_mtimes(2, m), 2)), idxPlus)
                cols = ml.ml_set_cow(cols, ml.flipud(colsPlus), ml.ml_colon(2, ml.ml_sub(m, 1)), idxPlus)
                rows = ml.ml_set_cow(rows, ml.ml_transpose(ml.ml_horzcat(rowsPlus, rowsPlus)), ml.ML_COLON, idxPlus)
                pivotPlus = ml.ml_get(pivotArray, ml.ml_ne(ml.ml_get(pivotArray, ml.ML_COLON, 1), 0), 1)
                pivots = ml.ml_set_cow(pivots, pivotPlus, idxPlus)
            if ml.ml_bool(ml.ml_ne(kminus, 0)):
                cols = ml.ml_set_cow(cols, colsMinus, ml.ml_colon(ml.ml_add(m, 1), ml.ml_sub(ml.ml_mtimes(2, m), 2)), idxMinus)
                cols = ml.ml_set_cow(cols, ml.ml_neg(ml.flipud(colsMinus)), ml.ml_colon(2, ml.ml_sub(m, 1)), idxMinus)
                rows = ml.ml_set_cow(rows, ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(rowsMinus), rowsMinus)), ml.ML_COLON, idxMinus)
                pivotMinus = ml.ml_get(pivotArray, ml.ml_ne(ml.ml_get(pivotArray, ml.ML_COLON, 2), 0), 2)
                pivots = ml.ml_set_cow(pivots, pivotMinus, idxMinus)
            if ml.ml_bool(removePole):
                cols = ml.ml_set_cow(cols, ml.ml_vertcat(ml.flipud(colPole), ml.ml_get(colPole, ml.ml_colon(2, ml.ml_sub(m, 1)))), ml.ML_COLON, 1)
                rows = ml.ml_set_cow(rows, ml.ml_horzcat(rowPole, rowPole), ml.ML_COLON, 1)
                pivots = ml.ml_set_cow(pivots, rowVal, 1)
        if ml.ml_bool(ml.ml_not(ml.isempty(pivotIndices))):
            pivotIndices = ml.ml_set_cow(pivotIndices, ml.ml_add(ml.ml_get(pivotIndices, ml.ML_COLON, 1), 1), ml.ML_COLON, 1)
        if ml.ml_bool(removePole):
            pivotIndices = ml.ml_vertcat(ml.ml_horzcat(1, poleCol), pivotIndices)
            pivotArray = ml.ml_vertcat(ml.ml_horzcat(rowVal, 0), pivotArray)
            idxPlus = ml.ml_horzcat(1, idxPlus)
        return ml.ml_return_n(_nargout, pivotIndices, pivotArray, removePole, isHappy, cols, pivots, rows, idxPlus, idxMinus)

def PhaseTwo(h: Any = _UNSET, pivotIndices: Any = _UNSET, pivotArray: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET, vscale: Any = _UNSET, maxSample: Any = _UNSET, removePoles: Any = _UNSET, vectorize: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        cols = ml.ml_empty()
        pivots = ml.ml_empty()
        rows = ml.ml_empty()
        pivotLocations = ml.ml_empty()
        idxPlus = ml.ml_empty()
        idxMinus = ml.ml_empty()
        isHappy = ml.ml_empty()
        failure = ml.ml_empty()
        colData = ml.ml_empty()
        colsMinus = ml.ml_empty()
        colsPlus = ml.ml_empty()
        newRowsPlus = ml.ml_empty()
        pivotMinus = ml.ml_empty()
        pivotPlus = ml.ml_empty()
        rowData = ml.ml_empty()
        rowsMinus = ml.ml_empty()
        rowsPlus = ml.ml_empty()
        happy_columns = 0
        happy_rows = 0
        m = n
        colData = ml.ml_setfield(colData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.inf))
        colData = ml.ml_setfield(colData, 'vscale', vscale)
        rowData = ml.ml_setfield(rowData, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.inf))
        rowData = ml.ml_setfield(rowData, 'vscale', vscale)
        _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n, dom)
        x = _out_0
        y = _out_1
        rk = ml.size(pivotIndices, 1)
        id_rows = ml.ml_get(pivotIndices, ml.ML_COLON, 1)
        id_cols = ml.ml_get(pivotIndices, ml.ML_COLON, 2)
        row_pivots = ml.ml_get(y, id_rows)
        col_pivots = ml.ml_get(x, id_cols)
        numPosPivots = ml.sum(ml.ml_gt(ml.abs(ml.ml_get(pivotArray, ml.ML_COLON, 1)), 0))
        numMinusPivots = ml.sum(ml.ml_gt(ml.abs(ml.ml_get(pivotArray, ml.ML_COLON, 2)), 0))
        totalPivots = ml.ml_add(numPosPivots, numMinusPivots)
        pivotPlus = ml.zeros(numPosPivots, 1)
        pivotMinus = ml.zeros(numMinusPivots, 1)
        pivots = ml.zeros(totalPivots, 1)
        idxPlus = ml.zeros(numPosPivots, 1)
        idxMinus = ml.zeros(numMinusPivots, 1)
        failure = ml.false
        while ml.ml_bool((ml.ml_bool(ml.ml_not((ml.ml_bool(happy_columns) and ml.ml_bool(happy_rows)))) and ml.ml_bool(ml.ml_not(failure)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n, dom)
            x = _out_0
            y = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, col_pivots, y)
            xx = _out_0
            yy = _out_1
            newCols = ml.real(evaluate(h, ml.ml_add(xx, ml.pi), yy, vectorize))
            temp = ml.real(evaluate(h, xx, yy, vectorize))
            newColsPlus = ml.ml_mtimes(0.5, ml.ml_add(newCols, temp))
            newColsMinus = ml.ml_mtimes(0.5, ml.ml_sub(newCols, temp))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, row_pivots)
            xx = _out_0
            yy = _out_1
            newRows = ml.real(evaluate(h, xx, yy, vectorize))
            if ml.ml_bool(ml.ml_eq(ml.numel(row_pivots), 1)):
                newRows = ml.ml_transpose(ml.ml_get(newRows, ml.ML_COLON))
            newRowsPlus = ml.ml_mtimes(0.5, ml.ml_add(ml.ml_get(newRows, ml.ML_COLON, ml.ml_colon(ml.ml_add(n, 1), ml.ml_mtimes(2, n))), ml.ml_get(newRows, ml.ML_COLON, ml.ml_colon(1, n))))
            newRowsMinus = ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_get(newRows, ml.ML_COLON, ml.ml_colon(ml.ml_add(n, 1), ml.ml_mtimes(2, n))), ml.ml_get(newRows, ml.ML_COLON, ml.ml_colon(1, n))))
            colsPlus = ml.zeros(ml.ml_add(m, 1), numPosPivots)
            colsMinus = ml.zeros(ml.ml_add(m, 1), numMinusPivots)
            rowsPlus = ml.zeros(numPosPivots, n)
            rowsMinus = ml.zeros(numMinusPivots, n)
            plusCount = 1
            minusCount = 1
            pivotCount = 1
            if ml.ml_bool(removePoles):
                newRowsPlus = ml.ml_set_cow(newRowsPlus, ml.ml_get(pivotArray, 1, 1), 1, ml.ML_COLON)
            for ii in ml.ml_iter(ml.ml_colon(1, rk)):
                evp = ml.ml_get(pivotArray, ii, 1)
                evm = ml.ml_get(pivotArray, ii, 2)
                if ml.ml_bool((ml.ml_bool(ml.ml_ne(evp, 0)) and ml.ml_bool(ml.ml_ne(evm, 0)))):
                    colPlus = ml.ml_get(newColsPlus, ml.ML_COLON, ii)
                    rowPlus = ml.ml_get(newRowsPlus, ii, ml.ML_COLON)
                    colMinus = ml.ml_get(newColsMinus, ml.ML_COLON, ii)
                    rowMinus = ml.ml_get(newRowsMinus, ii, ml.ML_COLON)
                    colsPlus = ml.ml_set_cow(colsPlus, colPlus, ml.ML_COLON, plusCount)
                    rowsPlus = ml.ml_set_cow(rowsPlus, rowPlus, plusCount, ml.ML_COLON)
                    pivotPlus = ml.ml_set_cow(pivotPlus, evp, plusCount)
                    colsMinus = ml.ml_set_cow(colsMinus, colMinus, ml.ML_COLON, minusCount)
                    rowsMinus = ml.ml_set_cow(rowsMinus, rowMinus, minusCount, ml.ML_COLON)
                    pivotMinus = ml.ml_set_cow(pivotMinus, evm, minusCount)
                    newColsPlus = ml.ml_sub(newColsPlus, ml.ml_mtimes(colPlus, ml.ml_mtimes(ml.ml_get(rowPlus, id_cols), ml.ml_mrdivide(1, evp))))
                    newRowsPlus = ml.ml_sub(newRowsPlus, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, evp), ml.ml_get(colPlus, id_rows)), rowPlus))
                    newColsMinus = ml.ml_sub(newColsMinus, ml.ml_mtimes(colMinus, ml.ml_mtimes(ml.ml_get(rowMinus, id_cols), ml.ml_mrdivide(1, evm))))
                    newRowsMinus = ml.ml_sub(newRowsMinus, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, evm), ml.ml_get(colMinus, id_rows)), rowMinus))
                    if ml.ml_bool(ml.ml_ge(ml.abs(evp), ml.abs(evm))):
                        idxPlus = ml.ml_set_cow(idxPlus, pivotCount, plusCount)
                        idxMinus = ml.ml_set_cow(idxMinus, ml.ml_add(pivotCount, 1), minusCount)
                        pivots = ml.ml_set_cow(pivots, evp, pivotCount)
                        pivots = ml.ml_set_cow(pivots, evm, ml.ml_add(pivotCount, 1))
                    else:
                        idxMinus = ml.ml_set_cow(idxMinus, pivotCount, minusCount)
                        idxPlus = ml.ml_set_cow(idxPlus, ml.ml_add(pivotCount, 1), plusCount)
                        pivots = ml.ml_set_cow(pivots, evm, pivotCount)
                        pivots = ml.ml_set_cow(pivots, evp, ml.ml_add(pivotCount, 1))
                    plusCount = ml.ml_add(plusCount, 1)
                    minusCount = ml.ml_add(minusCount, 1)
                    pivotCount = ml.ml_add(pivotCount, 2)
                else:
                    if ml.ml_bool(ml.ml_ne(evp, 0)):
                        colPlus = ml.ml_get(newColsPlus, ml.ML_COLON, ii)
                        rowPlus = ml.ml_get(newRowsPlus, ii, ml.ML_COLON)
                        colsPlus = ml.ml_set_cow(colsPlus, colPlus, ml.ML_COLON, plusCount)
                        rowsPlus = ml.ml_set_cow(rowsPlus, rowPlus, plusCount, ml.ML_COLON)
                        pivotPlus = ml.ml_set_cow(pivotPlus, evp, plusCount)
                        idxPlus = ml.ml_set_cow(idxPlus, pivotCount, plusCount)
                        pivots = ml.ml_set_cow(pivots, evp, pivotCount)
                        plusCount = ml.ml_add(plusCount, 1)
                        pivotCount = ml.ml_add(pivotCount, 1)
                        newColsPlus = ml.ml_sub(newColsPlus, ml.ml_mtimes(colPlus, ml.ml_mtimes(ml.ml_get(rowPlus, id_cols), ml.ml_mrdivide(1, evp))))
                        newRowsPlus = ml.ml_sub(newRowsPlus, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, evp), ml.ml_get(colPlus, id_rows)), rowPlus))
                    else:
                        colMinus = ml.ml_get(newColsMinus, ml.ML_COLON, ii)
                        rowMinus = ml.ml_get(newRowsMinus, ii, ml.ML_COLON)
                        if ml.ml_bool((ml.ml_bool(ml.any(ml.isnan(ml.ml_get(newRowsMinus, ml.ML_COLON)))) or ml.ml_bool(ml.any(ml.isinf(ml.ml_get(newRowsMinus, ml.ML_COLON)))))):
                            ml.fprintf('Shit\\n')
                        colsMinus = ml.ml_set_cow(colsMinus, colMinus, ml.ML_COLON, minusCount)
                        rowsMinus = ml.ml_set_cow(rowsMinus, rowMinus, minusCount, ml.ML_COLON)
                        pivotMinus = ml.ml_set_cow(pivotMinus, evm, minusCount)
                        idxMinus = ml.ml_set_cow(idxMinus, pivotCount, minusCount)
                        pivots = ml.ml_set_cow(pivots, evm, pivotCount)
                        minusCount = ml.ml_add(minusCount, 1)
                        pivotCount = ml.ml_add(pivotCount, 1)
                        newColsMinus = ml.ml_sub(newColsMinus, ml.ml_mtimes(colMinus, ml.ml_mtimes(ml.ml_get(rowMinus, id_cols), ml.ml_mrdivide(1, evm))))
                        newRowsMinus = ml.ml_sub(newRowsMinus, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, evm), ml.ml_get(colMinus, id_rows)), rowMinus))
            if ml.ml_bool(removePoles):
                colsPlus = ml.ml_set_cow(colsPlus, 0, 1, ml.ml_colon(2, ml.ml_end(colsPlus, 1, 2)))
                colsPlus = ml.ml_set_cow(colsPlus, 0, ml.ml_end(colsPlus, 0, 2), ml.ml_colon(2, ml.ml_end(colsPlus, 1, 2)))
            elif ml.ml_bool(ml.ml_not(ml.isempty(colsPlus))):
                colsPlus = ml.ml_set_cow(colsPlus, 0, 1, ml.ML_COLON)
                colsPlus = ml.ml_set_cow(colsPlus, 0, ml.ml_end(colsPlus, 0, 2), ml.ML_COLON)
            if ml.ml_bool(ml.ml_not(ml.isempty(colsMinus))):
                colsMinus = ml.ml_set_cow(colsMinus, 0, 1, ml.ML_COLON)
                colsMinus = ml.ml_set_cow(colsMinus, 0, ml.ml_end(colsMinus, 0, 2), ml.ML_COLON)
            temp1 = ml.sum(ml.ml_horzcat(colsPlus, colsMinus), 2)
            temp2 = ml.sum(ml.ml_horzcat(colsPlus, ml.ml_neg(colsMinus)), 2)
            colValues = ml.ml_vertcat(ml.flipud(temp2), ml.ml_get(temp1, ml.ml_colon(2, m)))
            colTrigtech = trigtech.make(colValues, colData)
            happy_columns = ml.ml_dispatch('happinessCheck', colTrigtech, ml.ml_empty(), colValues, colData, pref)
            temp1 = ml.sum(ml.ml_vertcat(rowsPlus, rowsMinus), 1)
            temp2 = ml.sum(ml.ml_vertcat(rowsPlus, ml.ml_neg(rowsMinus)), 1)
            rowValues = ml.ml_transpose(ml.ml_horzcat(temp1, temp2))
            rowTrigtech = trigtech.make(rowValues, rowData)
            happy_rows = ml.ml_dispatch('happinessCheck', rowTrigtech, ml.ml_empty(), rowValues, rowData, pref)
            if ml.ml_bool(ml.ml_not(happy_columns)):
                m = ml.ml_mtimes(2, m)
                ii = ml.ml_horzcat(ml.ml_colon(1, ml.ml_sub(m, 1), 2), ml.ml_colon(ml.ml_add(m, 2), ml.ml_mtimes(2, m), 2))
                id_rows = ml.ml_get(ii, id_rows)
            if ml.ml_bool(ml.ml_not(happy_rows)):
                n = ml.ml_mtimes(2, n)
                id_cols = ml.ml_sub(ml.ml_mtimes(2, id_cols), 1)
            if ml.ml_bool(ml.ml_ge(ml.max(m, n), maxSample)):
                ml.warning('SPHEREFUN:constructor:notResolved', 'Unresolved with maximum length: %u.', ml.ml_add(maxSample, ml.mod(ml.ml_add(maxSample, 1), 2)))
                failure = ml.true
        cols = ml.zeros(ml.ml_sub(ml.ml_mtimes(2, ml.size(colsPlus, 1)), 2), totalPivots)
        cols = ml.ml_set_cow(cols, ml.ml_vertcat(ml.flipud(colsPlus), ml.ml_get(colsPlus, ml.ml_colon(2, ml.ml_sub(ml.ml_end(colsPlus, 0, 2), 1)), ml.ML_COLON)), ml.ML_COLON, idxPlus)
        cols = ml.ml_set_cow(cols, ml.ml_vertcat(ml.ml_neg(ml.flipud(colsMinus)), ml.ml_get(colsMinus, ml.ml_colon(2, ml.ml_sub(ml.ml_end(colsMinus, 0, 2), 1)), ml.ML_COLON)), ml.ML_COLON, idxMinus)
        rows = ml.zeros(ml.ml_mtimes(2, ml.size(rowsPlus, 2)), totalPivots)
        rows = ml.ml_set_cow(rows, ml.ml_transpose(ml.ml_horzcat(rowsPlus, rowsPlus)), ml.ML_COLON, idxPlus)
        rows = ml.ml_set_cow(rows, ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(rowsMinus), rowsMinus)), ml.ML_COLON, idxMinus)
        pivotLocations = ml.ml_horzcat(col_pivots, row_pivots)
        isHappy = ml.ml_and(happy_rows, happy_columns)
        return ml.ml_return_n(_nargout, cols, pivots, rows, pivotLocations, idxPlus, idxMinus, isHappy, failure)

def evaluate(h: Any = _UNSET, xx: Any = _UNSET, yy: Any = _UNSET, vectorize: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(vectorize):
        vals = ml.zeros(ml.size(yy, 1), ml.size(xx, 2))
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(yy, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 2))):
                vals = ml.ml_set_cow(vals, ml.feval(h, ml.ml_get(xx, 1, kk), ml.ml_get(yy, jj, 1)), jj, kk)
    else:
        vals = ml.feval(h, xx, yy)
    return vals

def getPoints(m: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        colat = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi)
        lat = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2))
        if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_sub(dom, colat), 0))):
            x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
            y = ml.ml_transpose(ml.linspace(0, ml.pi, ml.ml_add(m, 1)))
        elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_sub(dom, lat), 0))):
            x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
            y = ml.ml_transpose(ml.linspace(ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2), ml.ml_add(m, 1)))
        else:
            ml.error('SPHEREFUN:constructor:points2D:unkownDomain', 'Unrecognized domain.')
        return ml.ml_return_n(_nargout, x, y)

def myind2sub(siz: Any = _UNSET, ndx: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        row = ml.ml_empty()
        col = ml.ml_empty()
        vi = ml.ml_add(ml.rem(ml.ml_sub(ndx, 1), ml.ml_get(siz, 1)), 1)
        col = ml.ml_add(ml.ml_mrdivide(ml.ml_sub(ndx, vi), ml.ml_get(siz, 1)), 1)
        row = ml.ml_add(ml.ml_sub(vi, 1), 1)
        return ml.ml_return_n(_nargout, row, col)

def getTol(F: Any = _UNSET, hx: Any = _UNSET, hy: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        tol = ml.ml_empty()
        vscale = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, F)
        m = _out_0
        n = _out_1
        grid = ml.max(m, n)
        dfdx = ml.ml_mrdivide(ml.diff(ml.ml_get(F, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON), 1, 2), hx)
        dfdy = ml.ml_mrdivide(ml.diff(ml.ml_get(F, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1))), 1, 1), hy)
        Jac_norm = ml.max(ml.max(ml.abs(ml.ml_get(dfdx, ml.ML_COLON)), ml.abs(ml.ml_get(dfdy, ml.ML_COLON))))
        vscale = ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON)))
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_power(grid, ml.ml_mrdivide(2, 3)), ml.max(ml.abs(ml.ml_get(dom, ml.ML_COLON)))), ml.max(Jac_norm, vscale)), pseudoLevel)
        return ml.ml_return_n(_nargout, tol, vscale)

def adjustPivotLocations(pivLoc: Any = _UNSET, pivArray: Any = _UNSET) -> Any:
    pivLocNew = ml.ml_empty()
    pivLocNew = ml.zeros(ml.sum(ml.sum(ml.ml_ne(pivArray, 0))), 2)
    count = 1
    for j in ml.ml_iter(ml.ml_colon(1, ml.size(pivLoc, 1))):
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.ml_get(pivArray, j, 1), 0)) and ml.ml_bool(ml.ml_ne(ml.ml_get(pivArray, j, 2), 0)))):
            pivLocNew = ml.ml_set_cow(pivLocNew, ml.ml_get(pivLoc, j, ml.ML_COLON), count, ml.ML_COLON)
            pivLocNew = ml.ml_set_cow(pivLocNew, ml.ml_get(pivLoc, j, ml.ML_COLON), ml.ml_add(count, 1), ml.ML_COLON)
            count = ml.ml_add(count, 2)
        else:
            pivLocNew = ml.ml_set_cow(pivLocNew, ml.ml_get(pivLoc, j, ml.ML_COLON), count, ml.ML_COLON)
            count = ml.ml_add(count, 1)
    return pivLocNew

def checkPole(val: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pole = ml.ml_empty()
        constVal = ml.ml_empty()
        pole = ml.mean(val)
        stddev = ml.std(val)
        if ml.ml_bool((ml.ml_bool(ml.ml_le(stddev, ml.ml_mtimes(1e8, tol))) or ml.ml_bool(ml.ml_lt(stddev, ml.eps)))):
            constVal = 1
        else:
            constVal = 0
        return ml.ml_return_n(_nargout, pole, constVal)

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        pref = ml.ml_empty()
        fixedRank = ml.ml_empty()
        vectorize = ml.ml_empty()
        if ml.ml_bool(ml.isa(op, 'char')):
            op = str2op(op)
        if ml.ml_bool(ml.isa(op, 'function_handle')):
            if ml.ml_bool(ml.ml_le(ml.nargin(op), 1)):
                ml.error('CHEBFUN:SPHEREFUN:CONSTRUCTOR:toFewInputArgs', 'The function %s must accept 2 or 3 input arguments.', op)
            elif ml.ml_bool(ml.ml_eq(ml.nargin(op), 3)):
                op = (lambda op=op: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf(op, lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(op,lam,th,0)'))()
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi)
        fixedRank = ml.NaN
        fixedLength = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(varargin), 0)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))))):
            d = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            if ml.ml_bool(ml.ml_eq(ml.numel(d), 4)):
                dom = d
                if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(ml.ml_ctranspose(ml.ml_get(dom, ml.ML_COLON)), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))), 0)):
                    ml.error('CHEBFUN:SPHEREFUN:CONSTRUCTOR:domain', ml.ml_horzcat('The only domain presently supported in spherefun is [-pi pi]x[0 pi] in ', 'intrinstic (spherical) coordinates, which corresponds to colatitude.'))
            elif ml.ml_bool(ml.ml_eq(ml.numel(d), 2)):
                fixedLength = 1
                m = ml.ml_get(d, 1)
                n = ml.ml_get(d, 2)
            elif ml.ml_bool(ml.ml_eq(ml.numel(d), 1)):
                fixedRank = d
            else:
                ml.error('CHEBFUN:SPHEREFUN:CONSTRUCTOR:domain', ml.ml_horzcat('A domain is rarely given for spherefun, ', 'but it needs to be given by four corner values', 'in intrinstic coordinates.'))
        if ml.ml_bool(fixedLength):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(m, 0)) or ml.ml_bool(ml.ml_le(n, 0)))) or ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(m), m)), ml.eps)))) or ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(n), n)), ml.eps)))):
                ml.error('CHEBFUN:SPHEREFUN:constructor:parseInputs:domain2', ml.ml_horzcat('When constructing with fixed lengths, the values ', 'for the lengths must be positive integers.'))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(fixedRank, 0)) or ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(fixedRank), fixedRank)), ml.eps)))):
            ml.error('CHEBFUN:SPHEREFUN:constructor:parseInputs:domain3', ml.ml_horzcat('When constructing with a fixed rank, the value must ', 'be a positive integer.'))
        isPref = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.isa(p, 'chebfunpref')), "@(p)isa(p,'chebfunpref')"), varargin))
        if ml.ml_bool(ml.any(isPref)):
            pref = ml.ml_cell_get(varargin, isPref)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isPref)
        else:
            pref = chebfunpref()
        isEpsGiven = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strcmpi(p, 'eps')), "@(p)strcmpi(p,'eps')"), varargin))
        if ml.ml_bool(isEpsGiven):
            pseudoLevel = ml.ml_cell_get(varargin, ml.ml_add(isEpsGiven, 1))
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_add(isEpsGiven, ml.ml_colon(0, 1)))
        else:
            pseudoLevel = 0
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'cheb2Prefs'), 'chebfun2eps', ml.max(ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'), pseudoLevel))
        pref = ml.ml_setfield(pref, 'cheb2Prefs', _nested_tmp)
        vectorize = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strncmpi(p, 'vectori', 7)), "@(p)strncmpi(p,'vectori',7)"), varargin))
        if ml.ml_bool(vectorize):
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), vectorize)
            vectorize = ml.true
        else:
            vectorize = ml.false
        if ml.ml_bool((ml.ml_bool(ml.ml_not(vectorize)) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, vectorCheck, op, dom, ml.ml_getfield(pref, 'chebfuneps'))
            vectorize = _out_0
            op = _out_1
        isCoeffs = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strcmpi(p, 'coeffs')), "@(p)strcmpi(p,'coeffs')"), varargin))
        if ml.ml_bool(isCoeffs):
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isCoeffs)
            op = spherefun.coeffs2spherefun(op)
        if ml.ml_bool(fixedLength):
            _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n, dom)
            x = _out_0
            y = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
            xx = _out_0
            yy = _out_1
            if ml.ml_bool(ml.isa(op, 'spherefun')):
                op = ml.feval(op, xx, yy)
            else:
                op = evaluate(op, xx, yy, vectorize)
        return ml.ml_return_n(_nargout, op, dom, pref, fixedRank, vectorize)

def fixTheRank(g: Any = _UNSET, fixedRank: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    if ml.ml_bool(ml.ml_lt(fixedRank, 0)):
        ml.error('CHEBFUN:SPHEREFUN:constructor:fixTheRank:negative', 'Nonadaptive rank should be positive.')
    elif ml.ml_bool(ml.ml_gt(fixedRank, 0)):
        if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_getfield(g, 'pivotValues')), fixedRank)):
            g = ml.ml_setfield(g, 'cols', ml.ml_get(ml.ml_getfield(g, 'cols', False), ml.ML_COLON, ml.ml_colon(1, fixedRank)))
            g = ml.ml_setfield(g, 'rows', ml.ml_get(ml.ml_getfield(g, 'rows', False), ml.ML_COLON, ml.ml_colon(1, fixedRank)))
            g = ml.ml_setfield(g, 'pivotValues', ml.ml_get(ml.ml_getfield(g, 'pivotValues', False), ml.ml_colon(1, fixedRank)))
            g = ml.ml_setfield(g, 'idxPlus', ml.ml_get(ml.ml_getfield(g, 'idxPlus', False), ml.ml_le(ml.ml_getfield(g, 'idxPlus'), fixedRank)))
            g = ml.ml_setfield(g, 'idxMinus', ml.ml_get(ml.ml_getfield(g, 'idxMinus', False), ml.ml_le(ml.ml_getfield(g, 'idxMinus'), fixedRank)))
        elif ml.ml_bool(ml.ml_lt(ml.length(ml.ml_getfield(g, 'pivotValues')), fixedRank)):
            zcols = chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'cols'), 'domain'), 'trig')
            zrows = chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'rows'), 'domain'), 'trig')
            for jj in ml.ml_iter(ml.ml_colon(ml.length(ml.ml_getfield(g, 'pivotValues')), ml.ml_sub(fixedRank, 1))):
                g = ml.ml_setfield(g, 'cols', ml.ml_horzcat(ml.ml_getfield(g, 'cols'), zcols))
                g = ml.ml_setfield(g, 'rows', ml.ml_horzcat(ml.ml_getfield(g, 'rows'), zrows))
                g = ml.ml_setfield(g, 'pivotValues', ml.ml_vertcat(ml.ml_getfield(g, 'pivotValues'), 0))
    elif ml.ml_bool(ml.ml_eq(fixedRank, 0)):
        g = ml.ml_setfield(g, 'cols', chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'cols'), 'domain'), 'trig'))
        g = ml.ml_setfield(g, 'rows', chebfun(0, ml.ml_getfield(ml.ml_getfield(g, 'rows'), 'domain'), 'trig'))
        g = ml.ml_setfield(g, 'pivotValues', ml.Inf)
        g = ml.ml_setfield(g, 'idxPlus', ml.ml_empty())
        g = ml.ml_setfield(g, 'idxMinus', 1)
    return g

def vectorCheck(op: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vectorize = ml.ml_empty()
        B = ml.ml_empty()
        def throwVectorWarning() -> Any:
            ml.warning('CHEBFUN:SPHEREFUN:constructor:vectorize', ml.ml_horzcat('Function did not correctly evaluate on an array.\\n', "Turning on the 'vectorize' flag. Did you intend this?\\n", "Use the 'vectorize' flag in the SPHEREFUN constructor\\n", 'call to avoid this warning message.'))
            return None

        vectorize = ml.false
        if ml.ml_bool(ml.isa(op, 'spherefun')):
            return ml.ml_return_n(_nargout, vectorize, op)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_add(ml.ml_mrdivide(ml.ml_get(dom, ml.ml_colon(1, 2)), 3), ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), 3)), ml.ml_add(ml.ml_mrdivide(ml.ml_get(dom, ml.ml_colon(3, 4)), 2), ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), 3)))
        xx = _out_0
        yy = _out_1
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
                B = ml.ml_set_cow(B, ml.ml_get(op, ml.ml_get(xx, j, k), ml.ml_get(yy, j, k)), j, k)
        if ml.ml_bool(ml.any(ml.any(ml.ml_gt(ml.abs(ml.ml_sub(A, B)), ml.min(ml.ml_mtimes(1000, pseudoLevel), 1e-4))))):
            throwVectorWarning()
            vectorize = ml.true
        return ml.ml_return_n(_nargout, vectorize, op)

def str2op(op: Any = _UNSET) -> Any:
    depvar = ml.symvar(op)
    if ml.ml_bool(ml.ml_gt(ml.numel(depvar), 3)):
        ml.error('CHEBFUN:SPHEREFUN:constructor:str2op:depvars', 'Too many dependent variables in string input.')
    elif ml.ml_bool(ml.ml_eq(ml.numel(depvar), 1)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_add(ml.real(ml.ml_cell_get(depvar, 1)), ml.ml_mtimes(1j, ml.imag(ml.ml_cell_get(depvar, 1)))), ')', op))
    elif ml.ml_bool(ml.ml_eq(ml.numel(depvar), 2)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(depvar, 1), ',', ml.ml_cell_get(depvar, 2), ')', op))
    else:
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(depvar, 1), ',', ml.ml_cell_get(depvar, 2), ',', ml.ml_cell_get(depvar, 3), ')', op))
    return op

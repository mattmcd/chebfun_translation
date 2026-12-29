"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, op, *(varargin[0] if varargin else ()))
    op = _out_0
    dom = _out_1
    pref = _out_2
    vectorize = _out_3
    tech = pref.tech()
    tpref = ml.ml_getfield(tech, 'techPref')
    grid = ml.ml_getfield(tpref, 'minSamples')
    maxSample = 363
    pseudoLevel = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
    prefStruct = ml.ml_getfield(pref, 'cheb2Prefs')
    passSampleTest = ml.ml_getfield(prefStruct, 'sampleTest')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(3, 4)), ml.ml_get(dom, ml.ml_colon(5, 6)))
    xx = _out_0
    yy = _out_1
    zz = _out_2
    A = ml.ml_get(op, xx, yy, zz)
    if ml.ml_bool(ml.isscalar(A)):
        op = (lambda op=op: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_get(op, x, y, z), ml.ml_mtimes(0, x)), ml.ml_mtimes(0, y)), ml.ml_mtimes(0, z))), '@(x,y,z)op(x,y,z)+0*x+0*y+0*z'))()
    isHappy = 0
    m = grid
    n = grid
    p = grid
    for i in ml.ml_iter(ml.ml_colon(1, 10)):
        out = tech.tensorGrid(ml.ml_horzcat(m, n, p), dom)
        xx = ml.ml_cell_get(out, 1)
        yy = ml.ml_cell_get(out, 2)
        zz = ml.ml_cell_get(out, 3)
        F = ml.ml_get(op, xx, yy, zz)
        vscale = ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON)))
        if ml.ml_bool(ml.isinf(vscale)):
            ml.error('CHEBFUN:CHEBFUN3T:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(F, ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBFUN3T:constructor:nan', 'Function returned NaN when evaluated')
        coeffs3D = chebfun3t.vals2coeffs(F)
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, happinessCheck3D, coeffs3D, pref)
        isHappyX = _out_0
        isHappyY = _out_1
        isHappyZ = _out_2
        cutoffX2 = _out_3
        cutoffY2 = _out_4
        cutoffZ2 = _out_5
        isHappy = ml.ml_and(ml.ml_and(isHappyX, isHappyY), isHappyZ)
        m2 = m
        n2 = n
        p2 = p
        while ml.ml_bool(ml.ml_not(isHappy)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(isHappyX)) and ml.ml_bool(ml.ml_not(isHappyY)))) and ml.ml_bool(ml.ml_not(isHappyZ)))):
                break
            if ml.ml_bool(ml.ml_not(isHappyX)):
                m2 = gridRefinePhase2(m2, pref)
            if ml.ml_bool(ml.ml_not(isHappyY)):
                n2 = gridRefinePhase2(n2, pref)
            if ml.ml_bool(ml.ml_not(isHappyZ)):
                p2 = gridRefinePhase2(p2, pref)
            out = tech.tensorGrid(ml.ml_horzcat(m2, n2, p2), dom)
            xx = ml.ml_cell_get(out, 1)
            yy = ml.ml_cell_get(out, 2)
            zz = ml.ml_cell_get(out, 3)
            F = ml.ml_get(op, xx, yy, zz)
            coeffs3D = chebfun3t.vals2coeffs(F)
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, happinessCheck3D, coeffs3D, pref)
            isHappyX = _out_0
            isHappyY = _out_1
            isHappyZ = _out_2
            cutoffX2 = _out_3
            cutoffY2 = _out_4
            cutoffZ2 = _out_5
            isHappy = ml.ml_and(ml.ml_and(isHappyX, isHappyY), isHappyZ)
        if ml.ml_bool(isHappy):
            coeffs3D = ml.ml_get(coeffs3D, ml.ml_colon(1, cutoffX2), ml.ml_colon(1, cutoffY2), ml.ml_colon(1, cutoffZ2))
            f = ml.ml_setfield(f, 'coeffs', coeffs3D)
            f = ml.ml_setfield(f, 'vscale', ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON))))
            f = ml.ml_setfield(f, 'domain', dom)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, coeffs3D)
            m2 = _out_0
            n2 = _out_1
            p2 = _out_2
            if ml.ml_bool(passSampleTest):
                tol2 = getTol3D(xx, yy, zz, F, ml.length(xx), dom, pseudoLevel)
                pass_ = ml.ml_dispatch('sampleTest', f, op, tol2, vectorize)
                if ml.ml_bool(pass_):
                    break
        m = gridRefinePhase1(m)
        n = gridRefinePhase1(n)
        p = gridRefinePhase1(p)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(i, 10)) and ml.ml_bool(ml.ml_not(isHappy)))):
        ml.warning('CHEBFUN:CHEBFUN3T:constructor:notResolved', 'Unresolved with maximum CHEBFUN3T length: %u.', maxSample)
        f = ml.ml_setfield(f, 'coeffs', coeffs3D)
        f = ml.ml_setfield(f, 'vscale', ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON))))
        f = ml.ml_setfield(f, 'domain', dom)
    return f

def happinessCheck3D(simple_3D_coeffs: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        isHappyX = ml.ml_empty()
        isHappyY = ml.ml_empty()
        isHappyZ = ml.ml_empty()
        cutoffX2 = ml.ml_empty()
        cutoffY2 = ml.ml_empty()
        cutoffZ2 = ml.ml_empty()
        colChebtech = ml.sum(chebfun3t.unfold(ml.abs(simple_3D_coeffs), 1), 2)
        fCol = chebtech2(ml.ml_cell((ml.ml_empty(), colChebtech)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', fCol, ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), pref)
        isHappyX = _out_0
        cutoffX2 = _out_1
        rowChebtech = ml.sum(chebfun3t.unfold(ml.abs(simple_3D_coeffs), 2), 2)
        fRow = chebtech2(ml.ml_cell((ml.ml_empty(), rowChebtech)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', fRow, ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), pref)
        isHappyY = _out_0
        cutoffY2 = _out_1
        tubeChebtech = ml.sum(chebfun3t.unfold(ml.abs(simple_3D_coeffs), 3), 2)
        fTube = chebtech2(ml.ml_cell((ml.ml_empty(), tubeChebtech)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', fTube, ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), pref)
        isHappyZ = _out_0
        cutoffZ2 = _out_1
        return ml.ml_return_n(_nargout, isHappyX, isHappyY, isHappyZ, cutoffX2, cutoffY2, cutoffZ2)

def gridRefinePhase1(grid: Any = _UNSET) -> Any:
    grid = ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(grid))), 1))), 1)
    return grid

def gridRefinePhase2(grid: Any = _UNSET, pref: Any = _UNSET) -> Any:
    tech = pref.tech()
    if ml.ml_bool(ml.isa(tech, 'chebtech2')):
        grid = ml.ml_sub(ml.ml_mtimes(2, grid), 1)
    elif ml.ml_bool(ml.isa(tech, 'trigtech')):
        grid = ml.ml_mpower(2, ml.floor(ml.ml_add(ml.log2(grid), 1)))
    elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
        grid = ml.ml_mtimes(3, grid)
    else:
        ml.error('CHEBFUN:CHEBFUN3:constructor:gridRefinePhase2:techType', 'Technology is unrecognized.')
    return grid

def getTol3D(xx: Any = _UNSET, yy: Any = _UNSET, zz: Any = _UNSET, vals: Any = _UNSET, grid: Any = _UNSET, dom: Any = _UNSET, pseudoLevel: Any = _UNSET) -> Any:
    tol = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, vals)
    m = _out_0
    n = _out_1
    p = _out_2
    df_dx = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 1), ml.diff(ml.ml_get(xx, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 1))
    df_dy = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 2), ml.diff(ml.ml_get(yy, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(p, 1))), 1, 2))
    df_dz = ml.ml_rdivide(ml.diff(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ML_COLON), 1, 3), ml.diff(ml.ml_get(zz, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ML_COLON), 1, 3))
    J = ml.max(ml.max(ml.abs(df_dx), ml.abs(df_dy)), ml.abs(df_dz))
    Jac_norm = ml.max(ml.ml_get(J, ml.ML_COLON))
    vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
    tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(grid, ml.ml_mrdivide(4, 5)), ml.max(ml.abs(ml.ml_get(dom, ml.ML_COLON)))), ml.max(Jac_norm, vscale)), pseudoLevel)
    return tol

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (op,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        dom = ml.ml_empty()
        pref = ml.ml_empty()
        vectorize = ml.ml_empty()
        vectorize = 0
        pref = chebfunpref()
        if ml.ml_bool(ml.isa(op, 'char')):
            op = str2op(op)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic')))))))):
            dom = ml.ml_cell_get(varargin, 1)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic'))))))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 2), ml.ml_cell(('trig', 'periodic'))))))):
            dom = ml.ml_cell_get(varargin, 1)
            pref = ml.ml_setfield(pref, 'tech', trigtech)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic'))))))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            dom = ml.ml_cell_get(varargin, 3)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')))):
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 2))
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')))) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 3), ml.ml_cell(('trig', 'periodic'))))))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 3))
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'eps')))) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic'))))))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 3))
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'eps')))) and ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic')))))))):
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 3))
            dom = ml.ml_cell_get(varargin, 1)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')))) and ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 3), ml.ml_cell(('trig', 'periodic')))))))):
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 2))
            dom = ml.ml_cell_get(varargin, 3)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 2), ml.ml_cell(('trig', 'periodic'))))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 3), 'eps')))):
            dom = ml.ml_cell_get(varargin, 1)
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 4))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'eps')))) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 4), ml.ml_cell(('trig', 'periodic'))))))):
            dom = ml.ml_cell_get(varargin, 1)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 3))
            pref = ml.ml_setfield(pref, 'tech', trigtech)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic'))))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'eps')))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 3))
            dom = ml.ml_cell_get(varargin, 4)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('trig', 'periodic'))))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 3), 'eps')))):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            dom = ml.ml_cell_get(varargin, 2)
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 4))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 4), ml.ml_cell(('trig', 'periodic'))))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')))):
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 2))
            dom = ml.ml_cell_get(varargin, 3)
            pref = ml.ml_setfield(pref, 'tech', trigtech)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 5)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 3), ml.ml_cell(('trig', 'periodic'))))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')))):
            pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_cell_get(varargin, 2))
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            dom = ml.ml_cell_get(varargin, 4)
        else:
            ml.error('CHEBFUN:CHEBFUN3T:constructor', 'Domain not valid or fully determined.')
        return ml.ml_return_n(_nargout, op, dom, pref, vectorize)

def str2op(op: Any = _UNSET) -> Any:
    vars = ml.symvar(op)
    if ml.ml_bool(ml.ml_gt(ml.numel(vars), 3)):
        ml.error('CHEBFUN:CHEBFUN3T:constructor:str2op:depvars', 'Too many independent variables in string input.')
    else:
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ',', ml.ml_cell_get(vars, 2), ',', ml.ml_cell_get(vars, 3), ')', op))
    return op

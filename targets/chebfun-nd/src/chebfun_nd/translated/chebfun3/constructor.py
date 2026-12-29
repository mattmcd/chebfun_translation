"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, parseInputs, op, *(varargin[0] if varargin else ()))
    op = _out_0
    dom = _out_1
    pref = _out_2
    fiberDim = _out_3
    vectorize = _out_4
    isEqui = _out_5
    fixedRank = _out_6
    if ml.ml_bool((ml.ml_bool(isEqui) and ml.ml_bool(ml.ml_not(ml.isa(op, 'double'))))):
        ml.error('CHEBFUN:CHEBFUN3:constructor:equi', 'The EQUI flag is valid only when constructing from numeric data')
    if ml.ml_bool(ml.isa(op, 'chebfun3')):
        f = op
        return f
    elif ml.ml_bool(ml.isa(op, 'double')):
        f = chebfun3.chebfun3double(f, op, dom, pref, isEqui)
    elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'constructor'), 'classic')):
        f = chebfun3.chebfun3classic(f, op, pref, dom, vectorize, fiberDim)
    else:
        f = chebfun3.chebfun3f(f, op, pref, dom, vectorize)
    if ml.ml_bool(fixedRank):
        f = fixTheRank(f, fixedRank)
    return f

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
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'classic')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'cheb3Prefs'), 'constructor', 'classic')
                pref = ml.ml_setfield(pref, 'cheb3Prefs', _nested_tmp)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'chebfun3f')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'cheb3Prefs'), 'constructor', 'chebfun3f')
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

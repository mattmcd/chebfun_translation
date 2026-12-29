"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/linearize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
linopConstraint = LazySymbol('chebfun_target.translated.linopConstraint._class', 'linopConstraint')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def linearize(N: Any = _UNSET, u: Any = _UNSET, x: Any = _UNSET, linCheckFlag: Any = _UNSET, paramReshapeFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, u, x, linCheckFlag, paramReshapeFlag) if _a is not _UNSET])
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if u is not _UNSET:
            u = ml.ml_copy(u)
        L = ml.ml_empty()
        res = ml.ml_empty()
        isLinear = ml.ml_empty()
        tmp = ml.ml_empty()
        isLinear = ml.ml_true(1, 4)
        dom = ml.ml_getfield(N, 'domain')
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(u)))):
            zeroFun = chebfun(0, dom)
            nVars = ml.ml_dispatch('numVars', N)
            u = ml.repmat(ml.ml_cell((zeroFun,)), nVars, 1)
        else:
            if ml.ml_bool(ml.isa(u, 'chebmatrix')):
                nVars = ml.size(u, 1)
            elif ml.ml_bool(ml.isa(u, 'chebfun')):
                nVars = ml.ml_dispatch('numColumns', u)
            else:
                nVars = ml.numel(u)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(x)))):
            x = chebfun((lambda x: x), dom)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(linCheckFlag)))):
            linCheckFlag = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 5)) or ml.ml_bool(ml.isempty(linCheckFlag)))):
            paramReshapeFlag = 1
        if ml.ml_bool(ml.isa(u, 'chebmatrix')):
            u = ml.ml_getfield(u, 'blocks')
        if ml.ml_bool(ml.isnumeric(u)):
            tmp = ml.cell(ml.numel(u), 1)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(u))):
                tmp = ml.ml_cell_set(tmp, chebfun(ml.ml_get(u, k), ml.ml_getfield(N, 'domain')), k)
            u = tmp
        if ml.ml_bool(ml.ml_not(ml.iscell(u))):
            u = ml.ml_cell((u,))
        if ml.ml_bool(ml.ml_eq(ml.nargin(N), 1)):
            N = ml.ml_setfield(N, 'op', (lambda N=N: (lambda x, u: ml.ml_get(ml.ml_getfield(N, 'op', False), u)))())
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.nargin(N), 2)) and ml.ml_bool(ml.ml_gt(ml.numel(u), 1)))):
            nVars = ml.numel(u)
            cellArg = 1
        else:
            cellArg = 0
        isFun = ml.ml_not(ml.cellfun(ml.isnumeric, u))
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            u = ml.ml_cell_set(u, ml.ml_dispatch('seed', adchebfun(ml.ml_cell_get(u, k), ml.ml_getfield(N, 'domain')), k, isFun), k)
        try:
            if ml.ml_bool(cellArg):
                Nu = ml.feval(N, x, u)
            else:
                Nu = ml.feval(N, x, *ml.ml_cell_expand(u))
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            if ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:extrapolate:nansInfs')) or ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:rdivide:columnRdivide:divisionByZeroChebfun')))):
                ml.error('CHEBFUN:CHEBOP:linearize:invalidInitialGuess', ml.ml_horzcat('Failed to evaluate operator on the initial guess passed (or the ', 'one constructed \\nby CHEBOP). A potential cause might be ', 'division by a zero CHEBFUN. Please supply\\na valid initial ', "guess via the 'init' field of the CHEBOP."))
            else:
                ml.rethrow(ME)
        if ml.ml_bool(ml.ml_lt(ml.size(Nu, 1), ml.size(Nu, 2))):
            ml.warning('CHEBFUN:CHEBOP:linearize:vertcatOp', ml.ml_horzcat('N.op should return a column vector.\\n', 'Row vectors are deprecated and may not be supported in future releases.'))
        L = linop(ml.ml_vertcat(ml.get(Nu, 'jacobian')))
        res = ml.ml_vertcat(ml.get(Nu, 'func'))
        isLinear = ml.ml_set_cow(isLinear, ml.all(ml.all(ml.ml_vertcat(ml.get(Nu, 'linearity')))), 1)
        if ml.ml_bool((ml.ml_bool(linCheckFlag) and ml.ml_bool(ml.ml_not(ml.all(isLinear))))):
            L = linop()
            return ml.ml_return_n(_nargout, L, res, isLinear, u)
        L = ml.ml_setfield(L, 'domain', domain.merge(ml.ml_getfield(L, 'domain'), dom))
        isParam = ml.ml_and(ml.any(ml.any(ml.ml_not(ml.ml_getfield(L, 'isNotDiffOrInt')))), ml.all(ml.ml_getfield(L, 'isNotDiffOrInt'), 1))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.all(isFun)) and ml.ml_bool(ml.any(isParam)))) and ml.ml_bool(paramReshapeFlag))):
            u = ml.cellfun((lambda b: ml.ml_getfield(b, 'func')), u, 'UniformOutput', ml.false)
            for k in ml.ml_iter(ml.find(isParam)):
                u = ml.ml_cell_set(u, ml.feval(ml.ml_cell_get(u, k), ml.ml_get(ml.ml_getfield(L, 'domain', False), 1)), k)
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'linearize', N, u, x, linCheckFlag)
            L = _out_0
            res = _out_1
            isLinear = _out_2
            u = _out_3
            return ml.ml_return_n(_nargout, L, res, isLinear, u)
        BC = linopConstraint()
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, linearizeLRbc, ml.ml_getfield(N, 'lbc'), u, ml.ml_get(dom, 1), BC, cellArg)
            BC = _out_0
            isLinLeft = _out_1
            isLinear = ml.ml_set_cow(isLinear, isLinLeft, 2)
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, linearizeLRbc, ml.ml_getfield(N, 'rbc'), u, ml.ml_get(dom, ml.ml_end(dom, 0, 1)), BC, cellArg)
            BC = _out_0
            isLinRight = _out_1
            isLinear = ml.ml_set_cow(isLinear, isLinRight, 3)
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'bc')))):
            if ml.ml_bool(ml.strcmp(ml.ml_getfield(N, 'bc'), 'periodic')):
                contConds = ml.ml_dispatch('deriveContinuity', L, dom, ml.true)
                contConds = ml.ml_getfield(contConds, 'continuity')
                BC = ml.ml_dispatch('append', BC, ml.ml_getfield(contConds, 'functional'), ml.ml_getfield(contConds, 'values'))
                isLinear = ml.ml_set_cow(isLinear, ml.true, 4)
            else:
                if ml.ml_bool(ml.ml_not(ml.all(isFun))):
                    E = functionalBlock.feval(ml.ml_get(dom, 1), dom)
                    for paramCounter in ml.ml_iter(ml.find(ml.ml_not(isFun))):
                        _nested_tmp = ml.ml_setfield(ml.ml_cell_get(u, paramCounter), 'jacobian', ml.ml_mtimes(E, ml.ml_getfield(ml.ml_cell_get(u, paramCounter), 'jacobian')))
                        u = ml.ml_cell_set(u, _nested_tmp, paramCounter)
                if ml.ml_bool(ml.ml_eq(ml.nargin(ml.ml_getfield(N, 'bc')), 1)):
                    bcU = ml.ml_get(ml.ml_getfield(N, 'bc', False), ml.ml_cell_get(u, ml.ML_COLON))
                elif ml.ml_bool(cellArg):
                    bcU = ml.ml_get(ml.ml_getfield(N, 'bc', False), x, u)
                else:
                    bcU = ml.ml_get(ml.ml_getfield(N, 'bc', False), x, ml.ml_cell_get(u, ml.ML_COLON))
                bcU = checkConcat(bcU)
                vals = ml.cat(1, ml.get(bcU, 'func'))
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(bcU))):
                    J = ml.get(bcU, 'jacobian', k)
                    BC = ml.ml_dispatch('append', BC, J, ml.ml_get(vals, k))
                    jumps = ml.get(bcU, 'jumpLocations', k)
                    L = ml.ml_dispatch('addGivenJumpAt', L, jumps)
                isLinear = ml.ml_set_cow(isLinear, ml.all(ml.all(ml.get(bcU, 'linearity'))), 4)
                L = ml.ml_setfield(L, 'domain', domain.merge(ml.ml_getfield(L, 'domain'), ml.ml_getfield(ml.ml_getfield(BC, 'functional'), 'domain')))
        if ml.ml_bool((ml.ml_bool(linCheckFlag) and ml.ml_bool(ml.ml_not(ml.all(isLinear))))):
            L = linop()
            return ml.ml_return_n(_nargout, L, res, isLinear, u)
        L = ml.ml_setfield(L, 'constraint', BC)
        if ml.ml_bool(ml.ml_eq(_nargout, 4)):
            for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                u = ml.ml_cell_set(u, ml.ml_getfield(ml.ml_cell_get(u, k), 'func'), k)
            u = chebmatrix(u)
        return ml.ml_return_n(_nargout, L, res, isLinear, u)

def linearizeLRbc(op: Any = _UNSET, u: Any = _UNSET, evalPoint: Any = _UNSET, BC: Any = _UNSET, cellArg: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        isLinLR = ml.ml_empty()
        if ml.ml_bool(cellArg):
            lrBC = ml.feval(op, u)
        else:
            lrBC = ml.ml_get(op, ml.ml_cell_get(u, ml.ML_COLON))
        lrBC = checkConcat(lrBC)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(lrBC))):
            lrBCk = ml.ml_dispatch('getElement', lrBC, k)
            lrBCk = ml.feval(lrBCk, evalPoint)
            BC = ml.ml_dispatch('append', BC, ml.ml_getfield(lrBCk, 'jacobian'), ml.ml_getfield(lrBCk, 'func'))
        isLinLR = ml.all(ml.all(ml.get(lrBC, 'linearity')))
        return ml.ml_return_n(_nargout, BC, isLinLR)

def checkConcat(bc: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_gt(ml.size(bc, 2), 1)):
        ml.warning('CHEBFUN:CHEBOP:linearize:bcConcat', ml.ml_horzcat('CHEBOP conditions should be vertically concatenated with\\n', "a ';', not horizontally with a ','. Horizontal concatenation may\\n", 'not be supported in future releases.'))
        bc = ml.ml_transpose(bc)
    return bc

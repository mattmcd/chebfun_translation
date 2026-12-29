"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/solvebvpNonlinear.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solvebvpNonlinear(N: Any = _UNSET, rhs: Any = _UNSET, L: Any = _UNSET, u0: Any = _UNSET, res: Any = _UNSET, pref: Any = _UNSET, displayInfo: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        u = ml.ml_empty()
        info = ml.ml_empty()
        dampingInfo = ml.ml_empty()
        normDeltaVec = ml.ml_empty()
        maxIter = ml.ml_getfield(pref, 'maxIter')
        bvpTol = ml.ml_getfield(pref, 'bvpTol')
        bvpTolNonlinear = ml.ml_mtimes(200, bvpTol)
        prefDamping = ml.ml_getfield(pref, 'damping')
        damping = prefDamping
        u = u0
        x = chebfun((lambda x: x), ml.ml_getfield(N, 'domain'))
        newtonCounter = 0
        success = 0
        giveUp = 0
        maxIterExceeded = 0
        terminate = 0
        normDeltaVec = ml.zeros(maxIter, 1)
        lambda_ = 1
        res = ml.ml_sub(res, rhs)
        errEst = ml.inf
        dampingInfo = ml.ml_setfield(dampingInfo, 'errTol', bvpTolNonlinear)
        dampingInfo = ml.ml_setfield(dampingInfo, 'normDeltaOld', ml.ml_empty())
        dampingInfo = ml.ml_setfield(dampingInfo, 'normDeltaBar', ml.ml_empty())
        dampingInfo = ml.ml_setfield(dampingInfo, 'lambda_', lambda_)
        dampingInfo = ml.ml_setfield(dampingInfo, 'lambdaMin', ml.ml_getfield(pref, 'lambdaMin'))
        dampingInfo = ml.ml_setfield(dampingInfo, 'newtonCounter', newtonCounter)
        dampingInfo = ml.ml_setfield(dampingInfo, 'deltaBar', ml.ml_empty())
        dampingInfo = ml.ml_setfield(dampingInfo, 'damping', damping)
        dampingInfo = ml.ml_setfield(dampingInfo, 'x', x)
        dampingInfo = ml.ml_setfield(dampingInfo, 'giveUp', 0)
        diffOrder = ml.ml_getfield(L, 'diffOrder')
        while ml.ml_bool(ml.ml_not(terminate)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.linsolve, L, res, pref, ml.ml_dispatch('vscale', u))
            delta = _out_0
            disc = _out_1
            converged = _out_2
            if ml.ml_bool(ml.ml_not(converged)):
                giveUp = ml.true
                break
            delta = ml.ml_neg(delta)
            normDelta = ml.norm(delta)
            dampingInfo = ml.ml_setfield(dampingInfo, 'normDelta', normDelta)
            if ml.ml_bool(ml.ml_eq(newtonCounter, 0)):
                if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(normDelta, ml.sum(ml.ml_dispatch('vscale', u))), bvpTol)):
                    ml.ml_get(displayInfo, 'exactInitial', pref)
                    info = ml.ml_setfield(info, 'error', ml.NaN)
                    info = ml.ml_setfield(info, 'normDelta', normDelta)
                    return ml.ml_return_n(_nargout, u, info)
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, displayInfo, 'init', u0, pref)
                    displayFig = _out_0
                    displayTimer = _out_1
            if ml.ml_bool(damping):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'dampingErrorBased', N, u, rhs, delta, L, disc, dampingInfo, pref)
                u = _out_0
                dampingInfo = _out_1
                errEst = ml.NaN
                lambda_ = ml.ml_getfield(dampingInfo, 'lambda_')
                cFactor = ml.ml_getfield(dampingInfo, 'cFactor')
                damping = ml.ml_getfield(dampingInfo, 'damping')
                giveUp = ml.ml_getfield(dampingInfo, 'giveUp')
                success = ml.ml_getfield(dampingInfo, 'success')
            else:
                if ml.ml_bool(ml.ml_eq(newtonCounter, 0)):
                    cFactor = ml.NaN
                else:
                    cFactor = ml.ml_mrdivide(normDelta, normDeltaOld)
                    if ml.ml_bool(ml.ml_ge(cFactor, 1)):
                        damping = prefDamping
                        if ml.ml_bool(damping):
                            continue
                        else:
                            u = ml.ml_add(u, delta)
                    else:
                        errEst = ml.ml_mrdivide(normDelta, ml.ml_sub(1, ml.ml_mpower(cFactor, 2)))
                        lambda_ = 1
                        u = ml.ml_add(u, delta)
            newtonCounter = ml.ml_add(newtonCounter, 1)
            dampingInfo = ml.ml_setfield(dampingInfo, 'newtonCounter', newtonCounter)
            normDeltaVec = ml.ml_set_cow(normDeltaVec, normDelta, newtonCounter)
            normDeltaOld = normDelta
            dampingInfo = ml.ml_setfield(dampingInfo, 'normDeltaOld', normDeltaOld)
            len_ = ml.max(ml.cellfun(ml.length, ml.ml_get(ml.ml_getfield(u, 'blocks', False), ml.ML_COLON)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, displayInfo, 'iter', u, delta, newtonCounter, normDelta, cFactor, ml.length(ml.ml_cell_get(delta, 1)), lambda_, len_, displayFig, displayTimer, pref)
            displayTimer = _out_0
            stopReq = _out_1
            if ml.ml_bool(ml.ml_lt(errEst, bvpTolNonlinear)):
                success = 1
            elif ml.ml_bool(ml.ml_gt(newtonCounter, maxIter)):
                maxIterExceeded = 1
            elif ml.ml_bool(stopReq):
                pass
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'linearize', N, u, x)
                L = _out_0
                res = _out_1
                res = ml.ml_sub(res, rhs)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(success) or ml.ml_bool(maxIterExceeded))) or ml.ml_bool(ml.ml_eq(giveUp, 1)))) or ml.ml_bool(stopReq))):
                break
        errEstBC = normBCres(N, u, x, diffOrder, pref)
        if ml.ml_bool(success):
            ml.ml_get(displayInfo, 'final', u, delta, newtonCounter, errEst, errEstBC, displayFig, displayTimer, pref)
        elif ml.ml_bool(maxIterExceeded):
            ml.warning('CHEBFUN:CHEBOP:solvebvpNonlinear:maxIter', ml.ml_horzcat('Newton iteration failed. Maximum number of iterations exceeded.\\n', 'See help cheboppref for how to increase the number of steps allowed.'))
        elif ml.ml_bool(giveUp):
            ml.warning('CHEBFUN:CHEBOP:solvebvpNonlinear:notConvergent', ml.ml_horzcat('Newton iteration failed.\\n', 'Please try supplying a better initial guess via the .init field \\n', 'of the chebop.'))
        info = ml.ml_setfield(info, 'normDelta', ml.ml_get(normDeltaVec, ml.ml_colon(1, newtonCounter)))
        info = ml.ml_setfield(info, 'error', errEst)
        info = ml.ml_setfield(info, 'converged', success)
        return ml.ml_return_n(_nargout, u, info)

def normBCres(N: Any = _UNSET, u: Any = _UNSET, x: Any = _UNSET, diffOrder: Any = _UNSET, pref: Any = _UNSET) -> Any:
    bcNorm = ml.ml_empty()
    bcNorm = 0
    if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.nargin(N), 2)) and ml.ml_bool(ml.ml_gt(ml.max(ml.size(u)), 1)))):
        cellArg = 1
    else:
        cellArg = 0
    uBlocks = ml.ml_getfield(u, 'blocks')
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))):
        if ml.ml_bool(cellArg):
            lbcU = ml.ml_get(ml.ml_getfield(N, 'lbc', False), u)
        else:
            lbcU = ml.ml_get(ml.ml_getfield(N, 'lbc', False), ml.ml_cell_get(uBlocks, ml.ML_COLON))
        if ml.ml_bool(ml.isa(lbcU, 'chebfun')):
            bcNorm = ml.ml_add(bcNorm, ml.sum(ml.ml_power(ml.feval(lbcU, ml.ml_get(ml.ml_getfield(N, 'domain', False), 1)), 2)))
        elif ml.ml_bool(ml.isa(lbcU, 'chebmatrix')):
            for k in ml.ml_iter(ml.ml_colon(1, ml.max(ml.size(lbcU)))):
                lbcUk = ml.ml_cell_get(lbcU, k)
                bcNorm = ml.ml_add(bcNorm, ml.ml_mpower(ml.feval(lbcUk, ml.ml_get(ml.ml_getfield(N, 'domain', False), 1)), 2))
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))):
        if ml.ml_bool(cellArg):
            rbcU = ml.ml_get(ml.ml_getfield(N, 'rbc', False), u)
        else:
            rbcU = ml.ml_get(ml.ml_getfield(N, 'rbc', False), ml.ml_cell_get(uBlocks, ml.ML_COLON))
        if ml.ml_bool(ml.isa(rbcU, 'chebfun')):
            bcNorm = ml.ml_add(bcNorm, ml.sum(ml.ml_power(ml.feval(rbcU, ml.ml_get(ml.ml_getfield(N, 'domain', False), ml.ml_end(ml.ml_getfield(N, 'domain', False), 0, 1))), 2)))
        elif ml.ml_bool(ml.isa(rbcU, 'chebmatrix')):
            for k in ml.ml_iter(ml.ml_colon(1, ml.max(ml.size(rbcU)))):
                rbcUk = ml.ml_cell_get(rbcU, k)
                bcNorm = ml.ml_add(bcNorm, ml.ml_mpower(ml.feval(rbcUk, ml.ml_get(ml.ml_getfield(N, 'domain', False), ml.ml_end(ml.ml_getfield(N, 'domain', False), 0, 1))), 2))
    disc = pref.discretization()
    tech = disc.returnTech()
    techUsed = tech()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'bc')))) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), trigcolloc)))):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(N, 'bc'), 'char')) and ml.ml_bool(ml.strcmpi(ml.ml_getfield(N, 'bc'), 'periodic')))) or ml.ml_bool(ml.ml_dispatch('isPeriodicTech', techUsed)))):
            bcU = 0
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(uBlocks))):
                for l in ml.ml_iter(ml.ml_colon(0, ml.max(ml.ml_get(diffOrder, ml.ML_COLON, k)))):
                    bcU = ml.ml_add(bcU, ml.ml_mpower(ml.ml_sub(ml.feval(ml.diff(ml.ml_cell_get(uBlocks, k), l), ml.ml_get(ml.ml_getfield(N, 'domain', False), ml.ml_end(ml.ml_getfield(N, 'domain', False), 0, 1))), ml.feval(ml.diff(ml.ml_cell_get(uBlocks, k), l), ml.ml_get(ml.ml_getfield(N, 'domain', False), 1))), 2))
            bcNorm = ml.ml_add(bcNorm, bcU)
        else:
            if ml.ml_bool(cellArg):
                bcU = ml.ml_get(ml.ml_getfield(N, 'bc', False), x, u)
            else:
                bcU = ml.ml_get(ml.ml_getfield(N, 'bc', False), x, ml.ml_cell_get(uBlocks, ml.ML_COLON))
            bcNorm = ml.ml_add(bcNorm, ml.ml_power(ml.norm(bcU, 2), 2))
    bcNorm = ml.sqrt(bcNorm)
    return bcNorm

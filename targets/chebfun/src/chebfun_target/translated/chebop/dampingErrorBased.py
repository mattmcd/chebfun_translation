"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/dampingErrorBased.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dampingErrorBased(N: Any = _UNSET, u: Any = _UNSET, rhs: Any = _UNSET, delta: Any = _UNSET, L: Any = _UNSET, disc: Any = _UNSET, dampingInfo: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if dampingInfo is not _UNSET:
            dampingInfo = ml.ml_copy(dampingInfo)
        errTol = ml.ml_getfield(dampingInfo, 'errTol')
        lambda_ = ml.ml_getfield(dampingInfo, 'lambda_')
        lambdaMin = ml.ml_getfield(dampingInfo, 'lambdaMin')
        newtonCounter = ml.ml_getfield(dampingInfo, 'newtonCounter')
        normDelta = ml.ml_getfield(dampingInfo, 'normDelta')
        normDeltaBar = ml.ml_getfield(dampingInfo, 'normDeltaBar')
        normDeltaOld = ml.ml_getfield(dampingInfo, 'normDeltaOld')
        deltaBar = ml.ml_getfield(dampingInfo, 'deltaBar')
        x = ml.ml_getfield(dampingInfo, 'x')
        giveUp = ml.ml_getfield(dampingInfo, 'giveUp')
        numberOfInputs = ml.nargin(N)
        accept = 0
        initPrediction = 1
        success = 0
        while ml.ml_bool(ml.ml_not(accept)):
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(newtonCounter, 0)) and ml.ml_bool(initPrediction))):
                mu = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(normDeltaOld, normDeltaBar), ml.ml_mtimes(ml.norm(ml.ml_sub(deltaBar, delta), 'fro'), normDelta)), lambda_)
                lambda_ = ml.min(1, mu)
                initPrediction = 0
            if ml.ml_bool(ml.ml_lt(lambda_, lambdaMin)):
                uTrial = ml.ml_add(u, delta)
                accept = 1
                normDeltaOld = normDelta
                initPrediction = 1
                lambda_ = 1
                giveUp = ml.ml_add(giveUp, ml.ml_mrdivide(1, 2))
                cFactor = ml.NaN
                continue
            uTrial = ml.ml_add(u, ml.ml_mtimes(lambda_, delta))
            if ml.ml_bool(ml.ml_lt(numberOfInputs, 2)):
                NopTrial = ml.feval(N, uTrial)
            else:
                NopTrial = ml.feval(N, x, uTrial)
            if ml.ml_bool((ml.ml_bool(ml.isa(NopTrial, 'chebfun')) and ml.ml_bool(ml.ml_gt(ml.size(NopTrial, 2), 1)))):
                NopTrial = chebmatrix(ml.ml_transpose(ml.ml_dispatch('cheb2cell', NopTrial)))
            deResFunTrial = ml.ml_sub(NopTrial, rhs)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.linsolve, L, deResFunTrial, disc, ml.ml_dispatch('vscale', u), pref)
            deltaBar = _out_0
            disc = _out_1
            converged = _out_2
            if ml.ml_bool(ml.ml_not(converged)):
                giveUp = ml.true
                break
            deltaBar = ml.ml_neg(deltaBar)
            normDeltaBar = ml.norm(deltaBar)
            cFactor = ml.ml_mrdivide(normDeltaBar, normDelta)
            muPrime = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, normDelta), ml.ml_mpower(lambda_, 2)), ml.norm(ml.ml_sub(deltaBar, ml.ml_mtimes(ml.ml_sub(1, lambda_), delta)), 'fro'))
            if ml.ml_bool(ml.ml_ge(cFactor, 1)):
                lambda_ = ml.min(muPrime, ml.ml_mtimes(0.5, lambda_))
                continue
            lambdaPrime = ml.min(1, muPrime)
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(lambdaPrime, 1)) and ml.ml_bool(ml.ml_lt(normDeltaBar, errTol)))):
                u = ml.ml_add(uTrial, deltaBar)
                success = 1
                giveUp = 0
                break
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(lambdaPrime, 1)) and ml.ml_bool(ml.ml_lt(cFactor, 0.5)))):
                dampingInfo = ml.ml_setfield(dampingInfo, 'damping', 0)
            else:
                dampingInfo = ml.ml_setfield(dampingInfo, 'damping', 1)
            if ml.ml_bool(ml.ml_ge(lambdaPrime, ml.ml_mtimes(4, lambda_))):
                lambda_ = lambdaPrime
                continue
            accept = 1
            giveUp = 0
        u = uTrial
        dampingInfo = ml.ml_setfield(dampingInfo, 'lambda_', lambda_)
        dampingInfo = ml.ml_setfield(dampingInfo, 'cFactor', cFactor)
        dampingInfo = ml.ml_setfield(dampingInfo, 'normDeltaBar', normDeltaBar)
        dampingInfo = ml.ml_setfield(dampingInfo, 'deltaBar', deltaBar)
        dampingInfo = ml.ml_setfield(dampingInfo, 'giveUp', giveUp)
        dampingInfo = ml.ml_setfield(dampingInfo, 'success', success)
        return ml.ml_return_n(_nargout, u, dampingInfo)

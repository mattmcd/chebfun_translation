"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/plateauCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plateauCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, values, data, pref) if _a is not _UNSET])
        ishappy = ml.ml_empty()
        cutOff = ml.ml_empty()
        epslevels = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = f.techPref()
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        elif ml.ml_bool(ml.isnumeric(pref)):
            epslevel = pref
        else:
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        coeff = ml.ml_getfield(f, 'coeffs')
        n = ml.length(coeff)
        if ml.ml_bool(ml.any(ml.isnan(coeff))):
            ml.error('CHEBFUN:CHEBTECH:plateauCheck:nanEval', 'Function returned NaN when evaluated.')
        maxvals = ml.max(ml.abs(values), ml.ml_empty(), 1)
        if ml.ml_bool(ml.ml_eq(ml.max(maxvals), 0)):
            ishappy = ml.true
            cutOff = 1
            return ml.ml_return_n(_nargout, ishappy, cutOff)
        elif ml.ml_bool(ml.any(ml.isinf(maxvals))):
            ishappy = ml.false
            cutOff = n
            return ml.ml_return_n(_nargout, ishappy, cutOff)
        n90 = ml.ceil(ml.ml_mtimes(0.90, n))
        absCoeff = ml.abs(ml.ml_get(coeff, ml.ml_colon(1, n90), ml.ML_COLON))
        vscl = ml.max(absCoeff, ml.ml_empty(), 1)
        vscl = ml.max(ml.ml_vertcat(vscl, ml.ml_getfield(data, 'vscale')))
        absCoeff = ml.ml_mtimes(absCoeff, ml.diag(ml.ml_rdivide(1, vscl)))
        numCol = ml.size(coeff, 2)
        ishappy = ml.ml_false(1, numCol)
        epslevels = ml.zeros(1, numCol)
        cutOff = ml.zeros(1, numCol)
        for m in ml.ml_iter(ml.ml_colon(1, numCol)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, checkColumn, ml.ml_get(absCoeff, ml.ML_COLON, m), epslevel)
            ishappy = ml.ml_set_cow(ishappy, _out_0, m)
            epslevels = ml.ml_set_cow(epslevels, _out_1, m)
            cutOff = ml.ml_set_cow(cutOff, _out_2, m)
            if ml.ml_bool(ml.ml_not(ml.ml_get(ishappy, m))):
                break
        ishappy = ml.all(ishappy)
        cutOff = ml.max(cutOff)
        return ml.ml_return_n(_nargout, ishappy, cutOff)

def checkColumn(absCoeff: Any = _UNSET, epslevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        ishappy = ml.false
        n = ml.length(absCoeff)
        cutoff = ml.ml_add(4, ml.find(ml.ml_ge(absCoeff, ml.ml_mrdivide(epslevel, 50)), 1, 'last'))
        if ml.ml_bool(ml.ml_lt(cutoff, ml.ml_mtimes(0.95, n))):
            ishappy = ml.true
        else:
            thresh = ml.max(ml.ml_mtimes(ml.ml_mrdivide(2, 3), ml.log(epslevel)), ml.log(1e-7))
            logAbs = ml.log(absCoeff)
            logAbs = ml.max(logAbs, ml.log(ml.ml_mrdivide(ml.eps, 1000)))
            winSize = 6
            winMax = logAbs
            for k in ml.ml_iter(ml.ml_colon(1, winSize)):
                winMax = ml.max(ml.ml_get(winMax, ml.ml_colon(1, ml.ml_sub(ml.ml_end(winMax, 0, 1), 1))), ml.ml_get(logAbs, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(logAbs, 0, 1))))
            n = ml.length(winMax)
            lag = 6
            LPA = ml.ml_mrdivide(ml.ml_horzcat(1, ml.zeros(1, ml.ml_sub(lag, 1)), ml.ml_neg(2), ml.zeros(1, ml.ml_sub(lag, 1)), 1), ml.ml_mpower(lag, 2))
            LPB = ml.ml_horzcat(1, ml.ml_neg(2), 1)
            smoothLAC = ml.filter(LPA, LPB, winMax)
            tOK = ml.ml_sub(ml.find(ml.ml_lt(smoothLAC, thresh), 1), lag)
            if ml.ml_bool((ml.ml_bool(ml.isempty(tOK)) or ml.ml_bool(ml.ml_lt(ml.ml_sub(n, tOK), 16)))):
                return ml.ml_return_n(_nargout, ishappy, epslevel, cutoff)
            LSWindow = 24
            A = ml.ml_horzcat(ml.ones(LSWindow, 1), ml.ml_mrdivide(ml.ml_ctranspose(ml.ml_colon(1, LSWindow)), LSWindow))
            index = ml.bsxfun(ml.ml_add, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(LSWindow, 1))), ml.ml_colon(1, ml.ml_sub(ml.length(smoothLAC), LSWindow)))
            LSLines = ml.ml_mldivide(A, ml.ml_get(smoothLAC, index))
            slopes = ml.ml_get(LSLines, 2, ml.ML_COLON)
            slopes = ml.ml_horzcat(ml.ml_nan(1, LSWindow), slopes)
            slopeMin = ml.min(slopes)
            tstart = ml.find(ml.ml_lt(slopes, ml.ml_mtimes(0.3, slopeMin)), 1, 'last')
            isSlow = ml.ml_gt(ml.ml_get(slopes, ml.ml_colon(tstart, ml.ml_end(slopes, 0, 1))), ml.ml_mtimes(0.01, slopeMin))
            slow = ml.ml_add(ml.ml_sub(tstart, 1), ml.find(isSlow))
            numHits = 6
            first = ml.find(ml.ml_eq(ml.ml_sub(ml.ml_get(slow, ml.ml_colon(numHits, ml.ml_end(slow, 0, 1))), ml.ml_get(slow, ml.ml_colon(1, ml.ml_add(ml.ml_sub(ml.ml_end(slow, 0, 1), numHits), 1)))), ml.ml_sub(numHits, 1)), 1)
            cutoff = ml.ml_get(slow, first)
            if ml.ml_bool(ml.isempty(cutoff)):
                cutoff = n
            if ml.ml_bool(ml.ml_lt(cutoff, n)):
                ishappy = ml.true
        if ml.ml_bool(ishappy):
            winEnd = ml.min(n, ml.ml_add(cutoff, 6))
            epslevel = ml.max(ml.ml_get(absCoeff, ml.ml_colon(cutoff, winEnd)))
        else:
            epslevel = ml.ml_get(absCoeff, n)
        epslevel = ml.max(epslevel, ml.eps)
        return ml.ml_return_n(_nargout, ishappy, epslevel, cutoff)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/linopV4Check.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def linopV4Check(f: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, values, pref) if _a is not _UNSET])
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        epslevel = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = f.techPref()
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        elif ml.ml_bool(ml.isnumeric(pref)):
            epslevel = pref
            pref = f.techPref()
        else:
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        coeff = ml.ml_getfield(f, 'coeffs')
        n = ml.length(coeff)
        if ml.ml_bool(ml.any(ml.isnan(coeff))):
            ml.error('CHEBFUN:FUN:plateauCheck:NaNeval', 'Function returned NaN when evaluated.')
        maxvals = ml.max(ml.abs(values), ml.ml_empty(), 1)
        if ml.ml_bool(ml.ml_eq(ml.max(maxvals), 0)):
            ishappy = ml.true
            cutoff = 1
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        elif ml.ml_bool(ml.any(ml.isinf(maxvals))):
            cutoff = n
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        n90 = ml.ceil(ml.ml_mtimes(0.90, n))
        absCoeff = ml.abs(ml.ml_get(coeff, ml.ml_colon(ml.ml_end(coeff, 0, 2), ml.ml_sub(ml.ml_add(ml.ml_end(coeff, 0, 2), 1), n90), ml.ml_neg(1)), ml.ML_COLON))
        vscl = ml.max(absCoeff, ml.ml_empty(), 1)
        vscl = ml.max(ml.ml_vertcat(ml.ml_get(vscl, ml.ML_COLON), ml.ml_dispatch('vscale', f)))
        absCoeff = ml.ml_mrdivide(absCoeff, vscl)
        numCol = ml.size(coeff, 2)
        ishappy = ml.ml_false(1, numCol)
        epslevel = ml.zeros(1, numCol)
        cutoff = ml.zeros(1, numCol)
        for m in ml.ml_iter(ml.ml_colon(1, numCol)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, checkColumn, ml.ml_get(absCoeff, ml.ML_COLON, m), ml.ml_getfield(pref, 'chebfuneps'))
            ishappy = ml.ml_set_cow(ishappy, _out_0, m)
            epslevel = ml.ml_set_cow(epslevel, _out_1, m)
            cutoff = ml.ml_set_cow(cutoff, _out_2, m)
            if ml.ml_bool(ml.ml_not(ml.ml_get(ishappy, m))):
                break
        epslevel = ml.max(epslevel)
        ishappy = ml.all(ishappy)
        return ml.ml_return_n(_nargout, ishappy, cutoff)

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
            tOK = ml.find(ml.ml_lt(winMax, thresh), 1)
            if ml.ml_bool((ml.ml_bool(ml.isempty(tOK)) or ml.ml_bool(ml.ml_lt(ml.ml_sub(n, tOK), 16)))):
                return ml.ml_return_n(_nargout, ishappy, epslevel, cutoff)
            diffMax = ml.diff(ml.conv(ml.ml_mrdivide(ml.ml_horzcat(1, 1, 1, 1), 4), ml.ml_get(winMax, ml.ml_colon(tOK, ml.ml_end(winMax, 0, 1)))))
            winMinDiffMax = diffMax
            winMinDiffMax = ml.min(ml.ml_get(winMinDiffMax, ml.ml_colon(1, ml.ml_sub(ml.ml_end(winMinDiffMax, 0, 1), 1))), ml.ml_get(diffMax, ml.ml_colon(2, ml.ml_end(diffMax, 0, 1))))
            cutoff = ml.find(ml.ml_gt(winMinDiffMax, ml.ml_mtimes(0.01, ml.min(winMinDiffMax))), 3)
            if ml.ml_bool(ml.isempty(cutoff)):
                cutoff = n
            else:
                cutoff = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_get(cutoff, ml.ml_end(cutoff, 0, 1)), tOK), 2), 3)
            if ml.ml_bool(ml.ml_lt(cutoff, n)):
                ishappy = ml.true
        if ml.ml_bool(ishappy):
            winEnd = ml.min(n, ml.ml_add(cutoff, 4))
            epslevel = ml.max(ml.ml_get(absCoeff, ml.ml_colon(cutoff, winEnd)))
        else:
            epslevel = ml.ml_get(absCoeff, n)
        epslevel = ml.max(epslevel, ml.eps)
        return ml.ml_return_n(_nargout, ishappy, epslevel, cutoff)

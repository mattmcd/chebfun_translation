"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/classicCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def classicCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, values, data, pref) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if data is not _UNSET:
            data = ml.ml_copy(data)
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        ac = ml.ml_empty()
        t = ml.ml_empty()
        n = ml.length(f)
        ishappy = ml.false
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = f.techPref()
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        elif ml.ml_bool(ml.isnumeric(pref)):
            epslevel = pref
        else:
            epslevel = ml.ml_getfield(pref, 'chebfuneps')
        if ml.ml_bool(ml.isscalar(epslevel)):
            epslevel = ml.repmat(epslevel, 1, ml.size(ml.ml_getfield(f, 'coeffs'), 2))
        if ml.ml_bool(ml.ml_lt(n, 2)):
            cutoff = n
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        if ml.ml_bool(ml.ml_eq(ml.max(ml.ml_getfield(data, 'vscale')), 0)):
            ishappy = ml.true
            cutoff = 1
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        elif ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(data, 'vscale')))):
            cutoff = n
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(data, 'vscale'), ml.eps, ml.ml_eq(ml.ml_getfield(data, 'vscale'), 0))
        data = ml.ml_setfield(data, 'vscale', _nested_tmp)
        if ml.ml_bool(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON)))):
            ml.error('CHEBFUN:FUN:classicCheck:NaNeval', 'Function returned NaN when evaluated.')
        if ml.ml_bool(ml.isempty(values)):
            values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        absCoeffs = ml.abs(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON))
        isEven = ml.ml_not(ml.mod(n, 2))
        if ml.ml_bool(isEven):
            f = ml.ml_setfield(f, 'coeffs', ml.ml_vertcat(ml.ml_get(absCoeffs, n, ml.ML_COLON), ml.ml_add(ml.ml_get(absCoeffs, ml.ml_colon(ml.ml_sub(n, 1), ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(absCoeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(n, 2), 1)), ml.ML_COLON)), ml.ml_get(absCoeffs, ml.ml_mrdivide(n, 2), ml.ML_COLON)))
        else:
            f = ml.ml_setfield(f, 'coeffs', ml.ml_vertcat(ml.ml_add(ml.ml_get(absCoeffs, ml.ml_colon(n, ml.ml_add(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(absCoeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1)), ml.ML_COLON)), ml.ml_get(absCoeffs, ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ML_COLON)))
        n = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
        ac = ml.bsxfun(ml.ml_rdivide, ml.abs(ml.ml_getfield(f, 'coeffs')), ml.ml_getfield(data, 'vscale'))
        _out_0, _out_1 = ml.ml_call_nargout(2, happinessRequirements, values, ml.ml_getfield(f, 'coeffs'), f.points(), data, epslevel)
        testLength = _out_0
        epslevel = _out_1
        if ml.ml_bool(ml.all(ml.ml_lt(ml.max(ml.ml_get(ac, ml.ml_colon(1, testLength), ml.ML_COLON)), epslevel))):
            ishappy = ml.true
            rowsWithLargeCoeffs = ml.any(ml.bsxfun(ml.ml_ge, ac, epslevel), 2)
            Tloc = ml.ml_sub(ml.find(rowsWithLargeCoeffs, 1, 'first'), 1)
            if ml.ml_bool(ml.isempty(Tloc)):
                cutoff = 1
                return ml.ml_return_n(_nargout, ishappy, cutoff)
            t = ml.ml_mtimes(ml.ml_mtimes(0.25, ml.eps), ml.ones(1, ml.size(ac, 2)))
            ac = ml.ml_get(ac, ml.ml_colon(1, Tloc), ml.ML_COLON)
            for k in ml.ml_iter(ml.ml_colon(1, ml.size(ac, 1))):
                ind = ml.ml_lt(ml.ml_get(ac, k, ml.ML_COLON), t)
                ac = ml.ml_set_cow(ac, ml.ml_get(t, ind), k, ind)
                ind = ml.ml_ge(ml.ml_get(ac, k, ml.ML_COLON), t)
                t = ml.ml_set_cow(t, ml.ml_get(ac, k, ind), ind)
            bang = ml.log(ml.ml_mtimes(1e3, ml.bsxfun(ml.ml_rdivide, epslevel, ac)))
            buck = ml.ml_sub(n, ml.ml_transpose(ml.ml_colon(1, Tloc)))
            Tbpb = ml.bsxfun(ml.ml_rdivide, bang, buck)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_get(Tbpb, ml.ml_colon(3, Tloc), ml.ML_COLON))
            ignored = _out_0
            perColTchop = _out_1
            Tchop = ml.min(perColTchop)
            cutoff = ml.ml_sub(ml.ml_sub(n, Tchop), 2)
            cutoff = ml.ml_sub(ml.ml_mtimes(2, cutoff), 1)
        else:
            cutoff = n
        return ml.ml_return_n(_nargout, ishappy, cutoff)

def happinessRequirements(values: Any = _UNSET, coeffs: Any = _UNSET, x: Any = _UNSET, data: Any = _UNSET, epslevel: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        testLength = ml.ml_empty()
        n = ml.size(coeffs, 1)
        minPrec = 1e-4
        testLength = ml.min(n, ml.max(3, ml.round(ml.ml_mrdivide(ml.ml_sub(n, 1), 8))))
        tailErr = ml.ml_mtimes(ml.eps, testLength)
        tailErr = ml.min(tailErr, minPrec)
        dy = ml.diff(values)
        dx = ml.ml_mtimes(ml.diff(x), ml.ones(1, ml.size(values, 2)))
        gradEst = ml.max(ml.abs(ml.ml_rdivide(dy, dx)))
        condEst = ml.ml_times(ml.ml_rdivide(ml.ml_eps(ml.ml_getfield(data, 'hscale')), ml.ml_getfield(data, 'vscale')), gradEst)
        condEst = ml.min(condEst, minPrec)
        epslevel = ml.max(ml.max(epslevel, condEst), tailErr)
        return ml.ml_return_n(_nargout, testLength, epslevel)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/standardCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
standardChop = LazySymbol('chebfun_target.translated.standardChop', 'standardChop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def standardCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, values, data, pref) if _a is not _UNSET])
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        coeffs = ml.abs(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
        n = _out_0
        m = _out_1
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(values)))):
            values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        isEven = ml.ml_eq(ml.mod(n, 2), 0)
        if ml.ml_bool(isEven):
            coeffs = ml.ml_vertcat(ml.ml_get(coeffs, n, ml.ML_COLON), ml.ml_add(ml.ml_get(coeffs, ml.ml_colon(ml.ml_sub(n, 1), ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(n, 2), 1)), ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_mrdivide(n, 2), ml.ML_COLON))
        else:
            coeffs = ml.ml_vertcat(ml.ml_add(ml.ml_get(coeffs, ml.ml_colon(n, ml.ml_add(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1)), ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ML_COLON))
        coeffs = ml.flipud(coeffs)
        coeffs = ml.ml_vertcat(ml.ml_get(coeffs, 1, ml.ML_COLON), ml.kron(ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON), ml.ml_vertcat(1, 1)))
        ishappy = ml.false
        cutoff = n
        if ml.ml_bool(ml.any(ml.isnan(coeffs))):
            ml.error('CHEBFUN:TRIGTECH:standardCheck:nanEval', 'Function returned NaN when evaluated.')
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = f.techPref()
            tol = ml.ml_getfield(pref, 'chebfuneps')
        elif ml.ml_bool(ml.isnumeric(pref)):
            tol = pref
        else:
            tol = ml.ml_getfield(pref, 'chebfuneps')
        if ml.ml_bool(ml.ml_ne(ml.size(tol, 2), m)):
            tol = ml.ml_mtimes(ml.ones(1, m), ml.max(tol))
        nrmf = ml.max(ml.abs(values), ml.ml_empty(), 1)
        tol = ml.ml_rdivide(ml.ml_times(tol, ml.ml_getfield(data, 'vscale')), nrmf)
        ishappy = ml.ml_false(1, m)
        cutoff = ml.zeros(1, m)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            cutoff = ml.ml_set_cow(cutoff, standardChop(ml.ml_get(coeffs, ml.ML_COLON, k), ml.ml_get(tol, k)), k)
            ishappy = ml.ml_set_cow(ishappy, ml.ml_lt(ml.ml_get(cutoff, k), n), k)
            if ml.ml_bool(ml.ml_eq(ml.mod(ml.ml_get(cutoff, k), 2), 0)):
                cutoff = ml.ml_set_cow(cutoff, ml.ml_mrdivide(ml.ml_get(cutoff, k), 2), k)
            else:
                cutoff = ml.ml_set_cow(cutoff, ml.ml_mrdivide(ml.ml_sub(ml.ml_get(cutoff, k), 1), 2), k)
            if ml.ml_bool(ml.ml_not(ml.ml_get(ishappy, k))):
                break
        ishappy = ml.all(ishappy)
        cutoff = ml.ml_add(ml.ml_mtimes(2, ml.max(cutoff)), 1)
        return ml.ml_return_n(_nargout, ishappy, cutoff)

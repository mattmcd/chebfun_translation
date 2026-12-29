"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/strictCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def strictCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, values, data, pref) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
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
        elif ml.ml_bool(ml.any(ml.isinf(ml.ml_get(ml.ml_getfield(data, 'vscale', False), ml.ML_COLON)))):
            cutoff = n
            return ml.ml_return_n(_nargout, ishappy, cutoff)
        if ml.ml_bool(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBTECH:strictCheck:nanEval', 'Function returned NaN when evaluated.')
        testLength = ml.min(n, ml.max(5, ml.round(ml.ml_mrdivide(ml.ml_sub(n, 1), 8))))
        ac = ml.bsxfun(ml.ml_rdivide, ml.abs(ml.ml_getfield(f, 'coeffs')), ml.ml_getfield(data, 'vscale'))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), 0, ml.bsxfun(ml.ml_le, ac, epslevel))
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
        tail = ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2), testLength), 1), ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2)), ml.ML_COLON)
        if ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(tail, ml.ML_COLON)))):
            cutoff = ml.find(ml.ml_gt(ml.max(ml.ml_getfield(f, 'coeffs'), ml.ml_empty(), 2), 0), 1, 'last')
            ishappy = ml.true
        else:
            cutoff = n
        return ml.ml_return_n(_nargout, ishappy, cutoff)

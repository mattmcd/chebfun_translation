"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/extrapolate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extrapolate(f: Any = _UNSET, values: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if values is not _UNSET:
            values = ml.ml_copy(values)
        maskNaN = ml.ml_empty()
        maskInf = ml.ml_empty()
        newvals = ml.ml_empty()
        maskNaN = ml.any(ml.isnan(values), 2)
        maskInf = ml.any(ml.isinf(values), 2)
        mask = ml.ml_or(maskNaN, maskInf)
        if ml.ml_bool(ml.any(mask)):
            n = ml.size(values, 1)
            x = f.chebpts(n)
            xgood = ml.ml_get(x, ml.ml_not(mask))
            if ml.ml_bool(ml.isempty(xgood)):
                ml.error('CHEBFUN:CHEBTECH:extrapolate:nansInfs', 'Too many NaNs/Infs to handle.')
            xbad = ml.ml_get(x, mask)
            w = f.barywts(n)
            w = ml.ml_get(w, ml.ml_not(mask))
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(xbad))):
                w = ml.ml_times(w, ml.ml_sub(xgood, ml.ml_get(xbad, k)))
            newvals = ml.zeros(ml.length(xbad), ml.size(values, 2))
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(xbad))):
                w2 = ml.ml_rdivide(w, ml.ml_sub(ml.ml_get(xbad, k), xgood))
                newvals = ml.ml_set_cow(newvals, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_transpose(w2), ml.ml_get(values, ml.ml_not(mask), ml.ML_COLON)), ml.sum(w2)), k, ml.ML_COLON)
            values = ml.ml_set_cow(values, newvals, mask, ml.ML_COLON)
        return ml.ml_return_n(_nargout, values, maskNaN, maskInf)

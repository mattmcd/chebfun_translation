"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/pivots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pivots(f: Any = _UNSET, str_: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, str_) if _a is not _UNSET])
    p = ml.ml_empty()
    p = ml.ml_getfield(f, 'pivotValues')
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool((ml.ml_bool(ml.strcmpi(str_, 'normalise')) or ml.ml_bool(ml.strcmpi(str_, 'normalize')))):
            cscl = ml.norm(ml.ml_getfield(f, 'cols'))
            rscl = ml.norm(ml.ml_getfield(f, 'rows'))
            p = ml.ml_times(ml.ml_times(p, cscl), rscl)
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:pivots:badInputs', 'Unrecognised second argument.')
    p = ml.ml_get(p, ml.ML_COLON)
    return p

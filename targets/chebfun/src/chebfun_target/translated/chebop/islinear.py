"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/islinear.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def islinear(N: Any = _UNSET, u: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, u) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        u = ml.ml_empty()
    try:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'linearize', N, u, ml.ml_empty(), 0)
        ignored1 = _out_0
        ignored2 = _out_1
        out = _out_2
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.strfind(ml.ml_getfield(ME, 'identifier'), 'notDifferentiable')))) or ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess')))):
            out = ml.false
        else:
            ml.rethrow(ME)
    return out

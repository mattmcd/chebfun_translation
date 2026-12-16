"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def qr(f: Any = _UNSET, outputFlag: Any = _UNSET, methodFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        R = ml.ml_empty()
        E = ml.ml_empty()
        R = ml.sqrt(ml.ml_dispatch('innerProduct', f, f))
        if ml.ml_bool(ml.isinf(R)):
            ml.error('CHEBFUN:SINGFUN:qr:infNorm', 'The L^2 norm of the input SINGFUN is infinite.')
        f = ml.ml_mrdivide(f, R)
        E = 1
        return ml.ml_return_n(_nargout, f, R, E)

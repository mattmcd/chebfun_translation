"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(f: Any = _UNSET) -> Any:
    vscl = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vscl = 0
        return vscl
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    m = ml.min(ml.max(m, 9), 2000)
    n = ml.min(ml.max(n, 9), 2000)
    vals = ml.ml_dispatch('sample', f, m, n)
    vscl = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
    return vscl

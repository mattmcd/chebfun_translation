"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/end.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def end(f: Any = _UNSET, k: Any = _UNSET, n: Any = _UNSET) -> Any:
    e = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(n, 2)):
        ml.error('CHEBFUN:separableApprox:end:ngt2', 'Index exceeds separableApprox dimensions.')
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_eq(k, 1)):
        e = ml.ml_get(dom, 2)
    elif ml.ml_bool(ml.ml_eq(k, 2)):
        e = ml.ml_get(dom, 4)
    return e

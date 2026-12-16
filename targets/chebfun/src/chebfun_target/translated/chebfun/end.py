"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/end.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def end(f: Any = _UNSET, k: Any = _UNSET, n: Any = _UNSET) -> Any:
    e = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(n, 2)):
        ml.error('CHEBFUN:CHEBFUN:end:ngt2', 'Index exceeds CHEBFUN dimensions.')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(k, 2)) and ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(k, 1)) and ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')))) and ml.ml_bool(ml.ml_gt(n, 1)))))):
        if ml.ml_bool(ml.isempty(f)):
            e = 0
        else:
            e = ml.ml_dispatch('numColumns', f)
    else:
        e = ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1))
    return e

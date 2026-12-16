"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/hscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def hscale(f: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    h = ml.norm(ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1))), ml.inf)
    if ml.ml_bool(ml.isinf(h)):
        h = 1
    return h

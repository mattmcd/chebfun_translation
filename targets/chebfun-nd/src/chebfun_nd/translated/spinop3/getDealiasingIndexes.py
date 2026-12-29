"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/getDealiasingIndexes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getDealiasingIndexes(_unused_0: Any = _UNSET, N: Any = _UNSET, nVars: Any = _UNSET) -> Any:
    idx = ml.ml_empty()
    toOne = ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), 1), ml.ceil(ml.ml_mrdivide(N, 6))), ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), ml.ceil(ml.ml_mrdivide(N, 6))))
    idx = ml.ml_false(N, N, N)
    idx = ml.ml_set_cow(idx, 1, toOne, toOne, toOne)
    idx = ml.repmat(idx, nVars, 1)
    return idx

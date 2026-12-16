"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/jump.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jump(f: Any = _UNSET, x: Any = _UNSET, c: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, x, c) if _a is not _UNSET])
    j = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        c = 0
    j = ml.ml_sub(ml.ml_sub(ml.feval(f, x, 'right'), ml.feval(f, x, 'left')), c)
    return j

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/mean3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean3(f: Any = _UNSET) -> Any:
    m = ml.ml_empty()
    m = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_dispatch('sum3', f), 3), ml.ml_mtimes(4, ml.pi))
    return m

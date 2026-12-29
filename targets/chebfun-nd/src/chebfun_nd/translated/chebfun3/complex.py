"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/complex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def complex(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(f))) or ml.ml_bool(ml.ml_not(ml.isreal(g))))):
        ml.error('CHEBFUN:CHEBFUN3:complex:notReal1', 'Inputs must be real.')
    h = ml.ml_add(f, ml.ml_mtimes(1j, g))
    return h

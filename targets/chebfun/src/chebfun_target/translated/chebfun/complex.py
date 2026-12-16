"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/complex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def complex(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, B) if _a is not _UNSET])
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isreal(A))):
        ml.error('CHEBFUN:CHEBFUN:complex:AisNotReal', 'Real input A must be real.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_not(ml.isreal(B))))):
        ml.error('CHEBFUN:CHEBFUN:complex:BisNotReal', 'Imaginary input B must be real.')
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        C = ml.ml_add(A, ml.ml_mtimes(1j, B))
    else:
        C = A
    return C

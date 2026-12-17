"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(A: Any = _UNSET, sr: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(sr), 1)) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_get(sr, 1), 'type'), '()')))) and ml.ml_bool(ml.ml_eq(ml.length(ml.ml_getfield(ml.ml_get(sr, 1), 'subs')), 1)))):
        B = ml.feval(A, ml.ml_cell_get(ml.ml_getfield(ml.ml_get(sr, 1), 'subs', False), 1))
    else:
        B = chebmatrix.subsref(A, sr)
    return B

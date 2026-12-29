"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        b = 1
        return b
    F = ml.ml_getfield(f, 'comp')
    b = (ml.ml_bool((ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_cell_get(F, 1))) and ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_cell_get(F, 2))))) and ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_cell_get(F, 3))))
    return b

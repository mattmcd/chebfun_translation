"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def assignColumns(f: Any = _UNSET, colIdx: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isa(g, 'classicfun')):
        f = ml.ml_setfield(f, 'onefun', ml.ml_dispatch('assignColumns', ml.ml_getfield(f, 'onefun'), colIdx, ml.ml_getfield(g, 'onefun')))
    else:
        f = ml.ml_setfield(f, 'onefun', ml.ml_dispatch('assignColumns', ml.ml_getfield(f, 'onefun'), colIdx, g))
    return f

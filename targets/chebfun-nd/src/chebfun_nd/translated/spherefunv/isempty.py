"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isempty(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(ml.ml_getfield(F, 'components'))):
        out = 1
        return out
    out = ml.cellfun(ml.isempty, ml.ml_getfield(F, 'components'), 'UniformOutput', ml.false)
    out = ml.all(ml.cell2mat(out))
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        r = ml.ml_empty()
        return r
    r = ml.roots(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), *(varargin[0] if varargin else ()))
    return r

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vals = ml.ml_empty()
        return vals
    F = ml.ml_getfield(f, 'comp')
    V1 = ml.feval(ml.ml_cell_get(F, 1), *(varargin[0] if varargin else ()))
    V2 = ml.feval(ml.ml_cell_get(F, 2), *(varargin[0] if varargin else ()))
    V3 = ml.feval(ml.ml_cell_get(F, 3), *(varargin[0] if varargin else ()))
    vals = ml.ml_horzcat(V1, V2, V3)
    return vals

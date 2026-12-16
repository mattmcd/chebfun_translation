"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/deriv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deriv(f: Any = _UNSET, xx: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, xx) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return out
    m = 1
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))):
            m = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_cell()
        else:
            m = 1
    elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
        m = ml.ml_cell_get(varargin, 2)
        varargin = ml.ml_cell_set(varargin, ml.ml_empty(), 2)
    if ml.ml_bool(ml.ml_eq(m, 0)):
        out = ml.feval(f, xx, *(varargin[0] if varargin else ()))
    else:
        out = ml.feval(ml.diff(f, m), xx, *(varargin[0] if varargin else ()))
    return out

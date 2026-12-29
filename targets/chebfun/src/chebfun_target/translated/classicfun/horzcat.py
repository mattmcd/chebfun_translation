"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/horzcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def horzcat(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    empties = ml.cellfun(ml.isempty, varargin)
    if ml.ml_bool(ml.all(empties)):
        out = ml.ml_cell_get(varargin, 1)
        return out
    else:
        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), empties)
    out = ml.ml_cell_get(varargin, 1)
    onefuns = ml.cellfun((lambda f: ml.ml_getfield(f, 'onefun')), varargin, 'UniformOutput', ml.false)
    out = ml.ml_setfield(out, 'onefun', ml.ml_horzcat(*ml.ml_cell_expand(onefuns)))
    return out

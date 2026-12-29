"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        vals = ml.ml_empty()
        return vals
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        ml.error('SPHEREFUN:SPHEREFUNV:feval:numInputs', 'Wrong number of evaluation points.')
    vals = ml.zeros(3, ml.numel(ml.ml_cell_get(varargin, 1)))
    for jj in ml.ml_iter(ml.ml_colon(1, 3)):
        vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), *(varargin[0] if varargin else ())), jj, ml.ML_COLON)
    return vals

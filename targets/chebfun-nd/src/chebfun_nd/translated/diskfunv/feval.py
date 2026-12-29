"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))):
        vals = ml.ml_empty()
        return vals
    F = ml.ml_cell_get(varargin, 1)
    x = ml.ml_cell_get(varargin, 2)
    nF = ml.ml_getfield(F, 'nComponents')
    vals = ml.zeros(nF, ml.length(x))
    vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1))))), 1, ml.ML_COLON)
    vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1))))), 2, ml.ML_COLON)
    return vals

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.ml_dispatch('sum3', f)
    else:
        if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfun')) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(varargin, 1), 2), 3)))):
            curve = ml.ml_cell_get(varargin, 1)
            xCurve = ml.ml_get(curve, ml.ML_COLON, 1)
            yCurve = ml.ml_get(curve, ml.ML_COLON, 2)
            zCurve = ml.ml_get(curve, ml.ML_COLON, 3)
            diffC = ml.diff(curve)
            ds_squared = ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_get(diffC, ml.ML_COLON, 1), 2), ml.ml_power(ml.ml_get(diffC, ml.ML_COLON, 2), 2)), ml.ml_power(ml.ml_get(diffC, ml.ML_COLON, 3), 2))
            I = ml.sum(ml.ml_times(ml.feval(f, xCurve, yCurve, zCurve), ml.sqrt(ds_squared)), ml.ml_getfield(curve, 'domain'))
        else:
            ml.error('CHEBFUN:CHEBFUN3:integral:badInputs', 'Unrecognised input arguments.')
    return I

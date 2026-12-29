"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/toValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toValues(disc: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    fx = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(f)):
        fx = f
        return fx
    x = ml.ml_dispatch('functionPoints', disc)
    fx = ml.ml_get(f, x)
    n = ml.ml_getfield(disc, 'dimension')
    csn = ml.ml_horzcat(0, ml.cumsum(n))
    dxloc = ml.ml_get(csn, ml.ml_colon(2, ml.ml_sub(ml.ml_end(csn, 0, 1), 1)))
    fx = ml.ml_set_cow(fx, ml.feval(f, ml.ml_get(x, dxloc), 'left'), dxloc)
    fx = ml.ml_set_cow(fx, ml.feval(f, ml.ml_get(x, dxloc), 'right'), ml.ml_add(dxloc, 1))
    return fx

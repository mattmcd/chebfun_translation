"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    z = ml.ml_empty()
    z = ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'Inv', False), x)
    mask = ml.isinf(x)
    z = ml.ml_set_cow(z, ml.sign(ml.ml_get(x, mask)), mask)
    out = ml.feval(ml.ml_getfield(f, 'onefun'), z)
    return out

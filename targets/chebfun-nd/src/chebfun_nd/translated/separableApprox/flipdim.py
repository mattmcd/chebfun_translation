"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/flipdim.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipdim(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_ne(ml.numel(dim), 1)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:flipdim:badDim1', 'DIM should be either 1 or 2.')
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = ml.flipud(f)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.fliplr(f)
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:flipdim:badDim2', 'Dimension not recognised.')
    return f

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/flipdim.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipdim(g: Any = _UNSET, dim: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(g)):
        return f
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = ml.flipud(g)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.fliplr(g)
    else:
        ml.error('CHEBFUN:DISKFUN:flipdim:badDim2', 'Dimension not recognised.')
    return f

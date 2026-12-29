"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isa(g, 'double')):
        f = ml.ml_setfield(f, 'pivotValues', ml.ml_mtimes(ml.ml_getfield(f, 'pivotValues'), g))
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:mrdivide:mrdivide', 'Not supported. Did you mean ./ ?')
    return f

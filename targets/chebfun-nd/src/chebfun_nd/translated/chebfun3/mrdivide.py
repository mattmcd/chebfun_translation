"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        return f
    if ml.ml_bool(ml.isa(g, 'double')):
        if ml.ml_bool(ml.isscalar(g)):
            if ml.ml_bool(ml.ml_eq(g, 0)):
                ml.error('CHEBFUN:CHEBFUN3:mrdivide:divisionByZero', 'Division by zero.')
        f = ml.ml_setfield(f, 'core', ml.ml_mrdivide(ml.ml_getfield(f, 'core'), g))
    else:
        ml.error('CHEBFUN:CHEBFUN3:mrdivide:mrdivide', 'Not supported. Did you mean ./ ?')
    return f

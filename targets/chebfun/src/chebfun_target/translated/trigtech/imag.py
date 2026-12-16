"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def imag(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isreal(f)):
        f = f.make(ml.zeros(1, ml.size(ml.ml_getfield(f, 'values'), 2)))
        f = ml.ml_setfield(f, 'ishappy', 1)
    else:
        f = ml.ml_setfield(f, 'values', ml.imag(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'isReal', ml.ml_true(1, ml.size(ml.ml_getfield(f, 'values'), 2)))
    return f

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/normal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normal(c: Any = _UNSET, unit: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (c, unit) if _a is not _UNSET])
    n = ml.ml_empty()
    n = ml.ml_mtimes(ml.ml_neg(1j), ml.diff(c))
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.strcmpi(unit, 'unit')):
            nrmn = ml.norm(n)
            if ml.ml_bool(ml.ml_eq(nrmn, 0)):
                ml.error('CHEBFUN:CHEBFUN:normal:zero', 'Normal vector is zero.')
            else:
                n = ml.ml_rdivide(n, nrmn)
        else:
            ml.error('CHEBFUN:CHEBFUN:normal:args', 'Second argument is not recognised.')
    n = ml.ml_horzcat(ml.real(n), ml.imag(n))
    return n

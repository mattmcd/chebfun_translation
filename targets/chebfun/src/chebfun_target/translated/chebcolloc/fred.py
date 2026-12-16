"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/fred.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fred(kernel: Any = _UNSET, disc: Any = _UNSET, oneVar: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (kernel, disc, oneVar) if _a is not _UNSET])
    F = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        oneVar = ml.false
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'functionPoints', disc)
    x = _out_0
    s = _out_1
    n = ml.ml_getfield(disc, 'dimension')
    if ml.ml_bool(oneVar):
        F = ml.ml_mtimes(ml.ml_get(kernel, x), ml.spdiags(ml.ml_transpose(s), 0, ml.sum(n), ml.sum(n)))
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ndgrid, x)
        X = _out_0
        Y = _out_1
        F = ml.ml_mtimes(ml.ml_get(kernel, X, Y), ml.spdiags(ml.ml_transpose(s), 0, ml.sum(n), ml.sum(n)))
    return F

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rank(N: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    A = ml.ml_getfield(N, 'coeffs')
    if ml.ml_bool(ml.iscell(A)):
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'S')))):
            r = ml.size(ml.ml_getfield(N, 'S'), 1)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
            U = _out_0
            S = _out_1
            V = _out_2
            r = ml.size(S, 1)
    else:
        r = ml.rank(A)
    return r

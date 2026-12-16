"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(A, 'chebtech'))) or ml.ml_bool(ml.ml_not(ml.isa(B, 'chebtech'))))) or ml.ml_bool(ml.ml_not(ml.strcmp(ml.class_(A), ml.class_(B)))))):
        ml.error('CHEBFUN:CHEBTECH:mldivide:chebtechMldivideUnknown', ml.ml_horzcat('Arguments to CHEBTECH mldivide must both be CHEBTECH objects', 'of the same type.'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A, 0)
    Q = _out_0
    R = _out_1
    X = ml.ml_mldivide(R, ml.ml_dispatch('innerProduct', Q, B))
    return X

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/coeffs3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs3(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, p: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, m, n, p) if _a is not _UNSET])
    C = ml.ml_empty()
    G = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        C = ml.ml_getfield(f, 'coeffs')
    else:
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            n = m
            p = m
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            p = n
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
        mf = _out_0
        nf = _out_1
        pf = _out_2
        F = ml.ml_getfield(f, 'coeffs')
        G = ml.zeros(m, n, pf)
        for k in ml.ml_iter(ml.ml_colon(1, pf)):
            G = ml.ml_set_cow(G, chebtech2.alias(ml.ml_transpose(trigtech.alias(ml.ml_transpose(ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)), n)), m), ml.ML_COLON, ml.ML_COLON, k)
        G = ml.permute(G, ml.ml_horzcat(3, 2, 1))
        C = ml.zeros(p, n, m)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            C = ml.ml_set_cow(C, trigtech.alias(ml.ml_get(G, ml.ML_COLON, ml.ML_COLON, k), p), ml.ML_COLON, ml.ML_COLON, k)
        C = ml.permute(C, ml.ml_horzcat(3, 2, 1))
    return C

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/discreteHOSVD.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discreteHOSVD(T: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        core = ml.ml_empty()
        U1 = ml.ml_empty()
        U2 = ml.ml_empty()
        U3 = ml.ml_empty()
        T1 = chebfun3.unfold(T, 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, T1, 'econ')
        U1 = _out_0
        T2 = chebfun3.unfold(T, 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, T2, 'econ')
        U2 = _out_0
        T3 = chebfun3.unfold(T, 3)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, T3, 'econ')
        U3 = _out_0
        core = chebfun3.txm(chebfun3.txm(chebfun3.txm(T, ml.ml_ctranspose(U1), 1), ml.ml_ctranspose(U2), 2), ml.ml_ctranspose(U3), 3)
        return ml.ml_return_n(_nargout, core, U1, U2, U3)

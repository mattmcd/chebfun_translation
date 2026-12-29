"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(X: Any = _UNSET, Y: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        U = ml.ml_empty()
        V = ml.ml_empty()
        U = chebfun2.vals2coeffs(X)
        V = chebfun2.vals2coeffs(Y)
        return ml.ml_return_n(_nargout, U, V)

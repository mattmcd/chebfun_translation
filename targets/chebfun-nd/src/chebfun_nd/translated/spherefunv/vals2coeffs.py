"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(X: Any = _UNSET, Y: Any = _UNSET, Z: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        U = ml.ml_empty()
        V = ml.ml_empty()
        W = ml.ml_empty()
        U = spherefun.vals2coeffs(X)
        V = spherefun.vals2coeffs(Y)
        W = spherefun.vals2coeffs(Z)
        return ml.ml_return_n(_nargout, U, V, W)

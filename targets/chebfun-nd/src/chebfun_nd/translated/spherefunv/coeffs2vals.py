"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(U: Any = _UNSET, V: Any = _UNSET, W: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        X = ml.ml_empty()
        Y = ml.ml_empty()
        Z = ml.ml_empty()
        X = spherefun.coeffs2vals(U)
        Y = spherefun.coeffs2vals(V)
        Z = spherefun.coeffs2vals(W)
        return ml.ml_return_n(_nargout, X, Y, Z)

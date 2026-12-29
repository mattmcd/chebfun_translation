"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(U: Any = _UNSET, V: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        X = ml.ml_empty()
        Y = ml.ml_empty()
        X = diskfun.vals2coeffs(U)
        Y = diskfun.vals2coeffs(V)
        return ml.ml_return_n(_nargout, X, Y)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(U: Any = _UNSET, V: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        X = ml.ml_empty()
        Y = ml.ml_empty()
        X = chebfun2.coeffs2vals(U)
        Y = chebfun2.coeffs2vals(V)
        return ml.ml_return_n(_nargout, X, Y)

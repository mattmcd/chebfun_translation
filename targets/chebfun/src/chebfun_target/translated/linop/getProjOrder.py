"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/getProjOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getProjOrder(L: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        projOrder = ml.ml_empty()
        d = ml.ml_empty()
        dRow = ml.ml_empty()
        dVar = ml.ml_empty()
        d = ml.ml_getfield(L, 'diffOrder')
        dRow = ml.max(d, ml.ml_empty(), 2)
        dVar = ml.max(d, ml.ml_empty(), 1)
        projOrder = ml.max(dVar, 0)
        return ml.ml_return_n(_nargout, projOrder, d, dRow, dVar)

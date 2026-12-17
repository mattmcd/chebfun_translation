"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
opDiscretization = LazySymbol('chebfun_target.translated.opDiscretization._class', 'opDiscretization')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def merge(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if B is not _UNSET:
            B = ml.ml_copy(B)
        _out_0, _out_1 = ml.ml_call_nargout(2, opDiscretization.merge, A, B)
        A = _out_0
        B = _out_1
        outputSpace = ml.max(ml.ml_getfield(A, 'outputSpace'), ml.ml_getfield(B, 'outputSpace'))
        A = ml.ml_setfield(A, 'outputSpace', outputSpace)
        B = ml.ml_setfield(B, 'outputSpace', outputSpace)
        return ml.ml_return_n(_nargout, A, B)

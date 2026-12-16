"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(disc: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'functionPoints', disc)
    ignored = _out_0
    S = _out_1
    return S

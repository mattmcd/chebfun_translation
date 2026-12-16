"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/reduce.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reduce(disc: Any = _UNSET, A: Any = _UNSET, S: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        PA = ml.ml_empty()
        P = ml.ml_empty()
        PS = ml.ml_empty()
        PA = ml.cell2mat(A)
        P = ml.speye(ml.length(PA))
        PS = P
        return ml.ml_return_n(_nargout, PA, P, PS)

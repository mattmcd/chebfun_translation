"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/looseCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def looseCheck(f: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        ml.error('CHEBFUN:CHEBTECH:looseCheck:notDone', 'This file is not implemented yet.')
        return ml.ml_return_n(_nargout, ishappy, cutoff)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/conv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conv(varargout: Any = _UNSET) -> Any:
    varargin = ml.ml_empty()
    ml.error('CHEBFUN:TRIGTECH:conv:NotSupported', 'CONV is not supported for trigtech objects. Use the function CIRCCONV.')
    return varargin

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/make.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def make(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    f = deltafun(*(varargin[0] if varargin else ()))
    return f

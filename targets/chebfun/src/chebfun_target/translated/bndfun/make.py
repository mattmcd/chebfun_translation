"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/make.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def make(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    f = bndfun(*(varargin[0] if varargin else ()))
    return f

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(d: Any = _UNSET, loc: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    F = ml.ml_empty()
    F = linop(functionalBlock.feval(loc, ml.double(d), *(varargin[0] if varargin else ())))
    return F

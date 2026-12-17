"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    B = ml.ml_empty()
    B = linop(chebmatrix.vertcat(*(varargin[0] if varargin else ())))
    return B

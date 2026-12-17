"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/diag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diag(f: Any = _UNSET, d: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    F = linop(operatorBlock.mult(f, ml.double(d)))
    return F

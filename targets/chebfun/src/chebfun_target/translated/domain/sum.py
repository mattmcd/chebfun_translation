"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(d: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    S = linop(functionalBlock.sum(ml.double(d)))
    return S

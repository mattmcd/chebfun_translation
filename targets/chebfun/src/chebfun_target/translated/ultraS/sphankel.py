"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/sphankel.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sphankel(r: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    r = ml.flipud(ml.ml_get(r, ml.ML_COLON))
    H = ml.fliplr(ml.triu(ultraS.sptoeplitz(r, r)))
    return H

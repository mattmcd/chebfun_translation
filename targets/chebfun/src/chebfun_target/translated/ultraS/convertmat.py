"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/convertmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def convertmat(n: Any = _UNSET, K1: Any = _UNSET, K2: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    S = ml.speye(n)
    for s in ml.ml_iter(ml.ml_colon(K1, K2)):
        S = ml.ml_mtimes(ultraS.spconvert(n, s), S)
    return S

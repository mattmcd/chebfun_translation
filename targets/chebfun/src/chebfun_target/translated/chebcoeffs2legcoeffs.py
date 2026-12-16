"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebcoeffs2legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs2legcoeffs(chebcoeffs: Any = _UNSET) -> Any:
    legcoeffs = ml.ml_empty()
    legcoeffs = cheb2leg(chebcoeffs)
    return legcoeffs

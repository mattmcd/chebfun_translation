"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legcoeffs2chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legcoeffs2chebcoeffs(legcoeffs: Any = _UNSET) -> Any:
    chebcoeffs = ml.ml_empty()
    chebcoeffs = leg2cheb(legcoeffs)
    return chebcoeffs

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/phiEval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def phiEval(l: Any = _UNSET, LR: Any = _UNSET, N: Any = _UNSET, dim: Any = _UNSET, nVars: Any = _UNSET) -> Any:
    phi = ml.ml_empty()
    phi = expinteg.phiFun(l)
    phi = ml.mean(ml.feval(phi, LR), 2)
    phi = ml.reshape(phi, ml.ml_mtimes(nVars, N), ml.ml_mpower(N, ml.ml_gt(dim, 1)), ml.ml_mpower(N, ml.ml_gt(dim, 2)))
    return phi

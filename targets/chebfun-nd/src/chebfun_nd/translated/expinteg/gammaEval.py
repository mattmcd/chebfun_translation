"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/gammaEval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gammaEval(j: Any = _UNSET, k: Any = _UNSET, LR: Any = _UNSET, N: Any = _UNSET, dim: Any = _UNSET, nVars: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = expinteg.gammaFun(j, k)
    g = ml.mean(ml.feval(g, LR), 2)
    g = ml.reshape(g, ml.ml_mtimes(nVars, N), ml.ml_mpower(N, ml.ml_gt(dim, 1)), ml.ml_mpower(N, ml.ml_gt(dim, 2)))
    return g

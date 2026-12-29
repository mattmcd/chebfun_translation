"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/psiEval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def psiEval(l: Any = _UNSET, C: Any = _UNSET, LR: Any = _UNSET, N: Any = _UNSET, dim: Any = _UNSET, nVars: Any = _UNSET) -> Any:
    psi = ml.ml_empty()
    phi = expinteg.phiFun(l)
    psi = ml.mean(ml.ml_mtimes(ml.ml_mpower(C, l), ml.feval(phi, ml.ml_mtimes(C, LR))), 2)
    psi = ml.reshape(psi, ml.ml_mtimes(nVars, N), ml.ml_mpower(N, ml.ml_gt(dim, 1)), ml.ml_mpower(N, ml.ml_gt(dim, 2)))
    return psi

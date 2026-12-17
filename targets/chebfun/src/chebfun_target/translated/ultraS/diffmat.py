"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_root_diffmat = LazySymbol('chebfun_target.translated.diffmat', 'diffmat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffmat(n: Any = _UNSET, m: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, m) if _a is not _UNSET])
    D = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        m = 1
    if ml.ml_bool(ml.ml_gt(m, 0)):
        D = ml.spdiags(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1))), 1, n, n)
        for s in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(m, 1))):
            D = ml.ml_mtimes(ml.spdiags(ml.ml_mtimes(ml.ml_mtimes(2, s), ml.ones(n, 1)), 1, n, n), D)
    else:
        D = ml.speye(n)
    return D

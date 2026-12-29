"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cheb2quasi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cheb2quasi(F: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.numel(F), 1)):
        G = F
        return G
    F = ml.num2cell(F)
    for k in ml.ml_iter(ml.ml_colon(ml.numel(F), 1, ml.ml_neg(1))):
        G = ml.ml_set_cow(G, ml.ml_cell_get(F, k), k)
    return G

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/scale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def scale(disc: Any = _UNSET, uFun: Any = _UNSET) -> Any:
    scl = ml.ml_empty()
    scl = ml.zeros(ml.numel(uFun), 1)
    tech = ml.ml_getfield(disc, 'returnTech')
    tech = tech()
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(uFun))):
        tmp = tech.coeffs2vals(ml.ml_cell_get(uFun, j))
        scl = ml.ml_set_cow(scl, ml.max(ml.abs(tmp)), j)
    scl = ml.max(scl)
    return scl

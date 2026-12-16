"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/mat2poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2poly(disc: Any = _UNSET, values: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    isFun = ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'isFunVariable')
    numVar = ml.length(isFun)
    f = ml.ml_dispatch('mat2fun', disc, values)
    c = ml.cell(numVar, 1)
    for i in ml.ml_iter(ml.ml_colon(1, numVar)):
        if ml.ml_bool(ml.ml_get(isFun, i)):
            c = ml.ml_cell_set(c, ml.ml_transpose(ml.get(ml.ml_cell_get(f, i), 'coeffs', 1)), i)
        else:
            c = ml.ml_cell_set(c, ml.ml_cell_get(f, i), i)
    return c

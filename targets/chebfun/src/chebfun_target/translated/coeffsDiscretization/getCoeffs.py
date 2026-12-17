"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/getCoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getCoeffs(source: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    if ml.ml_bool(ml.isa(source, 'chebmatrix')):
        c = ml.cell(ml.size(source))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(c))):
            try:
                c = ml.ml_cell_set(c, ml.ml_dispatch('toCoeff', ml.ml_cell_get(ml.ml_getfield(source, 'blocks', False), k)), k)
            except Exception:
                c = ml.ml_cell_set(c, ml.ml_empty(), k)
    else:
        try:
            c = ml.ml_cell((ml.ml_dispatch('toCoeff', source),))
        except Exception:
            c = ml.ml_cell()
    return c

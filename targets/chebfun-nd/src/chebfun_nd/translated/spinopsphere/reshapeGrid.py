"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/reshapeGrid.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reshapeGrid(_unused_0: Any = _UNSET, grid: Any = _UNSET) -> Any:
    if grid is not _UNSET:
        grid = ml.ml_copy(grid)
    ll = ml.ml_cell_get(grid, 1)
    tt = ml.ml_cell_get(grid, 2)
    N = ml.length(ll)
    ll = ml.ml_horzcat(ll, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(ll, ml.ML_COLON, ml.ml_end(ll, 1, 2))), ml.ml_get(ll, ml.ML_COLON, ml.ml_sub(ml.ml_end(ll, 1, 2), 1))))
    ll = ml.ml_vertcat(ll, ml.ml_get(ll, 1, ml.ML_COLON))
    tt = ml.ml_vertcat(tt, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(tt, ml.ml_end(tt, 0, 2), ml.ML_COLON)), ml.ml_get(tt, ml.ml_sub(ml.ml_end(tt, 0, 2), 1), ml.ML_COLON)))
    tt = ml.ml_horzcat(tt, ml.ml_get(tt, ml.ML_COLON, 1))
    ll = ml.ml_get(ll, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(N, 2), 1), ml.ml_end(ll, 0, 2)), ml.ML_COLON)
    tt = ml.ml_get(tt, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(N, 2), 1), ml.ml_end(tt, 0, 2)), ml.ML_COLON)
    grid = ml.ml_cell_set(grid, ll, 1)
    grid = ml.ml_cell_set(grid, tt, 2)
    return grid

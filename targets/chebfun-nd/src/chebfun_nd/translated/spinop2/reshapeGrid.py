"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop2/reshapeGrid.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reshapeGrid(_unused_0: Any = _UNSET, grid: Any = _UNSET) -> Any:
    if grid is not _UNSET:
        grid = ml.ml_copy(grid)
    xx = ml.ml_cell_get(grid, 1)
    yy = ml.ml_cell_get(grid, 2)
    xx = ml.ml_horzcat(xx, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(xx, ml.ML_COLON, ml.ml_end(xx, 1, 2))), ml.ml_get(xx, ml.ML_COLON, ml.ml_sub(ml.ml_end(xx, 1, 2), 1))))
    xx = ml.ml_vertcat(xx, ml.ml_get(xx, 1, ml.ML_COLON))
    yy = ml.ml_vertcat(yy, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(yy, ml.ml_end(yy, 0, 2), ml.ML_COLON)), ml.ml_get(yy, ml.ml_sub(ml.ml_end(yy, 0, 2), 1), ml.ML_COLON)))
    yy = ml.ml_horzcat(yy, ml.ml_get(yy, ml.ML_COLON, 1))
    grid = ml.ml_cell_set(grid, xx, 1)
    grid = ml.ml_cell_set(grid, yy, 2)
    return grid

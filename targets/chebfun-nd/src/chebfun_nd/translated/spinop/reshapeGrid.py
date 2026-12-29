"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/reshapeGrid.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reshapeGrid(_unused_0: Any = _UNSET, grid: Any = _UNSET) -> Any:
    if grid is not _UNSET:
        grid = ml.ml_copy(grid)
    xx = ml.ml_cell_get(grid, 1)
    xx = ml.ml_vertcat(xx, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(xx, ml.ml_end(xx, 0, 1))), ml.ml_get(xx, ml.ml_sub(ml.ml_end(xx, 0, 1), 1))))
    grid = ml.ml_cell_set(grid, xx, 1)
    return grid

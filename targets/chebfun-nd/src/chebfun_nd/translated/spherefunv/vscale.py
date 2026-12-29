"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.max(ml.ml_horzcat(ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1)), ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2)), ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 3))))
    return out

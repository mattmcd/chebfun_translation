"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    vscl = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
        vscl = ml.ml_set_cow(vscl, ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj)), jj, 1)
    out = ml.max(vscl)
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(F: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        L = ballfunv()
        return L
    L = ml.ml_vertcat(ml.ml_dispatch('laplacian', ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 1)), ml.ml_dispatch('laplacian', ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 2)), ml.ml_dispatch('laplacian', ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 3)))
    return L

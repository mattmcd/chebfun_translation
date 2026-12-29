"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_empty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_empty() -> Any:
    pass_ = ml.ml_empty()
    pass_ = 1
    F = spherefunv()
    try:
        ml.cross(F, F)
        ml.ml_transpose(F)
        ml.ml_dispatch('curl', F)
        ml.ml_dispatch('divergence', F)
        ml.dot(F, F)
        ml.ml_get(F, 1, 1)
        ml.isempty(F)
        ml.ml_sub(F, F)
        ml.ml_times(F, F)
        ml.norm(F)
        ml.ml_add(F, F)
        ml.ml_power(F, 2)
        ml.ml_mtimes(F, F)
        ml.ml_ctranspose(F)
        ml.ml_dispatch('vorticity', F)
        ml.ml_dispatch('normal', F)
    except Exception:
        pass_ = 0
    return pass_

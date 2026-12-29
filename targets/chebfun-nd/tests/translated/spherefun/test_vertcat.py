"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vertcat() -> Any:
    pass_ = ml.ml_empty()
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'))
    F = ml.ml_vertcat(f, f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', ml.ml_sub(ml.ml_get(F, 1), f)), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'))
    try:
        F = ml.ml_vertcat(f, f)
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 1, 2)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    F = spherefunv(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(1, z))), '@(x,y,z)cos(1+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(3, ml.inf, ml.inf))), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 1), 3), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 2), ml.inf), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 3), ml.inf), 4)
    return pass_

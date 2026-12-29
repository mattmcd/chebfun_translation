"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size() -> Any:
    pass_ = ml.ml_empty()
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)sin(x+y+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(2, ml.inf, ml.inf, ml.inf))), 1)
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'), ml.ml_anon((lambda x, y, z: ml.cos(z)), '@(x,y,z)cos(z)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(3, ml.inf, ml.inf, ml.inf))), 2)
    return pass_

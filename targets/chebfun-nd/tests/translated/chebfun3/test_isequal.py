"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal() -> Any:
    pass_ = ml.ml_empty()
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_sub(ml.ml_add(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)sin(x+y.^2-z.^3)'))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(f, f), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isequal(f, g)), 2)
    return pass_

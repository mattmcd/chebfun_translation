"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty() -> Any:
    pass_ = ml.ml_empty()
    f = spherefun()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(f), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isempty(f)), 2)
    return pass_

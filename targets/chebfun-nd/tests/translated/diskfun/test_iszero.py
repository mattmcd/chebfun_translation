"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero() -> Any:
    pass_ = ml.ml_empty()
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(0, ml.ml_mtimes(0, x))), '@(x,y)0+0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', f), 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 2)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isreal() -> Any:
    pass_ = ml.ml_empty()
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(x, y), z)), '@(x,y,z)x+y-z'))
    pass_ = ml.ml_set_cow(pass_, ml.isreal(f), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1j, x), y), z)), '@(x,y,z)1i*x+y-z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isreal(f)), 2)
    f = ml.real(chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1j, x), y), z)), '@(x,y,z)1i*x+y-z')))
    pass_ = ml.ml_set_cow(pass_, ml.isreal(f), 3)
    return pass_

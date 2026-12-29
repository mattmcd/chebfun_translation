"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_quiver3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_quiver3() -> Any:
    pass_ = ml.ml_empty()
    F = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    try:
        # command: hold off
        ml.ml_dispatch('quiver3', F)
        j = ml.ishold()
        # command: close all
        if ml.ml_bool(ml.ml_eq(j, 0)):
            pass_ = ml.ml_set_cow(pass_, 1, 1)
        else:
            pass_ = ml.ml_set_cow(pass_, 0, 1)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    return pass_

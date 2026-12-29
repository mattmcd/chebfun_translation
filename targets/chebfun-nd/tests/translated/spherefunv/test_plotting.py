"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    F = ml.ml_dispatch('grad', spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, ml.cos(ml.ml_times(y, z)))), '@(x,y,z)x.*cos(y.*z)')))
    try:
        # command: hold off
        ml.quiver(F)
        j = ml.ishold()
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

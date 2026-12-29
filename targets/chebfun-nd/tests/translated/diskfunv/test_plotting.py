"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    F = ml.ml_dispatch('grad', diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.cos(y))), '@(x,y)x.*cos(y)')))
    try:
        # command: hold off
        ml.quiver(F)
        j = ml.ishold()
        # command: close all
        if ml.ml_bool(ml.ml_eq(j, 0)):
            pass_ = ml.ml_set_cow(pass_, 1, 1)
        else:
            pass_ = ml.ml_set_cow(pass_, 0, 1)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    return pass_

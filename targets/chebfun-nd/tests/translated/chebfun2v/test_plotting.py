"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    F = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    try:
        # command: hold off
        ml.quiver(F)
        j = ml.ishold()
        ml.ml_dispatch('quiver3', F)
        j = ml.ishold()
        ml.surf(G)
        j = ml.ishold()
        # command: close all
        if ml.ml_bool(ml.ml_eq(j, 0)):
            pass_ = ml.ml_set_cow(pass_, 1, 1)
        else:
            pass_ = ml.ml_set_cow(pass_, 0, 1)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    return pass_

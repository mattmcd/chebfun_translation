"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(2, ml.inf, ml.inf))), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 1), 2), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 2), ml.inf), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 3), ml.inf), 4)
    F = ml.ml_ctranspose(F)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(ml.inf, ml.inf, 2))), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 1), ml.inf), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 2), ml.inf), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 3), 2), 8)
    return pass_

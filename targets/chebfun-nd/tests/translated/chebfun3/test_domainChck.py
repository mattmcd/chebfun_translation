"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_domainChck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_domainChck() -> Any:
    pass_ = ml.ml_empty()
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)cos(x+y+z)')
    gg = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)')
    f = chebfun3(ff)
    g = chebfun3(gg)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('domainCheck', f, g), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1, ml.ml_neg(3), 0)
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)cos(x+y+z)')
    gg = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)')
    f = chebfun3(ff, dom)
    g = chebfun3(gg, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('domainCheck', f, g), 2)
    return pass_

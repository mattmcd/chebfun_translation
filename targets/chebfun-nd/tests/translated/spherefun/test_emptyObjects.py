"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_emptyObjects.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_emptyObjects(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    f = spherefun()
    try:
        ml.ml_add(f, f)
        ml.ml_mtimes(2, f)
        ml.ml_mtimes(f, 2)
        ml.ml_power(f, 2)
        ml.ml_power(2, f)
        ml.ml_power(f, f)
        ml.sqrt(f)
        ml.sum(f)
        ml.integral2(f)
        ml.norm(f)
        ml.squeeze(f)
        ml.diff(f)
        ml.cos(f)
        ml.sin(f)
        ml.sinh(f)
        ml.ml_add(ml.ml_power(f, f), f)
        ml.diag(f)
        ml.trace(f)
        ml.mean(f)
        ml.ml_dispatch('minandmax2', f)
        ml.median(f)
        ml.flipud(f)
        ml.ml_dispatch('flipdim', f, 1)
        pass_ = 1
    except Exception:
        pass_ = 0
    return pass_

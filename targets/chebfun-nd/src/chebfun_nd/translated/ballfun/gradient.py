"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/gradient.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gradient(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    Vx = ml.diff(f, 1)
    Vy = ml.diff(f, 2)
    Vz = ml.diff(f, 3)
    v = ballfunv(Vx, Vy, Vz)
    return v

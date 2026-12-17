"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/deflationFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deflationFun(Nu: Any = _UNSET, u: Any = _UNSET, r: Any = _UNSET, p: Any = _UNSET, alp: Any = _UNSET, type: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_dispatch('deflationFun', Nu, u, chebmatrix(r), p, alp, type)
    return out

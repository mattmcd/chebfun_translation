"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/resetPointValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def resetPointValues(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        _nested_tmp = ml.ml_setfield(ml.ml_get(f, k), 'pointValues', chebfun.getValuesAtBreakpoints(ml.ml_getfield(ml.ml_get(f, k), 'funs')))
        f = ml.ml_set_cow(f, _nested_tmp, k)
    return f

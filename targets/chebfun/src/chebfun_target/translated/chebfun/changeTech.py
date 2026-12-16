"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/changeTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def changeTech(f: Any = _UNSET, newtech: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_not(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech'), newtech))):
        f = chebfun(f, ml.ml_getfield(f, 'domain'), 'tech', newtech)
    else:
        return f
    return f

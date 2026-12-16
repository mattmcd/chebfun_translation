"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/interp1.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def interp1(x: Any = _UNSET, y: Any = _UNSET, method: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, y, method, dom) if _a is not _UNSET])
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        dom = method
        method = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isnumeric(y))):
        y = ml.feval(y, x)
    p = chebfun.interp1(x, y, method, ml.double(dom))
    return p

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/sign.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sign(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    g = ml.ml_empty()
    g = ml.ml_getfield(f, 'smoothPart')
    if ml.ml_bool(ml.isreal(f)):
        g = ml.sign(g)
    else:
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = chebtech.techPref()
        g = ml.sign(g, pref)
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/hypot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def hypot(f: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, pref) if _a is not _UNSET])
    H = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        pref = chebfunpref()
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        f = ml.ml_dispatch('addBreaksAtRoots', f, pref)
    if ml.ml_bool(ml.isa(g, 'chebfun')):
        g = ml.ml_dispatch('addBreaksAtRoots', g, pref)
    H = ml.compose(f, ml.hypot, g, pref)
    return H

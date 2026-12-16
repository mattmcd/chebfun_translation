"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/log1p.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def log1p(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = chebfunpref()
    f = ml.ml_dispatch('addBreaks', f, ml.ml_dispatch('getRootsForBreaks', ml.ml_add(f, 1)))
    g = ml.compose(f, (lambda x: ml.log1p(x)), ml.ml_empty(), pref)
    return g

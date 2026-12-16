"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/reallog.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reallog(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        ml.error('CHEBFUN:CHEBFUN:reallog:complex', 'Reallog produced complex result.')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = chebfunpref()
    f = ml.ml_dispatch('addBreaksAtRoots', f)
    g = ml.compose(f, (lambda x: ml.ml_dispatch('reallog', x)), ml.ml_empty(), pref)
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    s = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        s = deltafun()
        return s
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))):
        s = ml.ml_add(g, f)
        return s
    if ml.ml_bool(ml.isa(g, 'double')):
        g = deltafun(ml.ml_add(ml.ml_mtimes(0, ml.ml_getfield(f, 'funPart')), g))
    elif ml.ml_bool(ml.isa(g, 'fun')):
        g = deltafun(g)
    funPart = ml.ml_add(ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'funPart'))
    _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeDeltas, ml.ml_getfield(f, 'deltaMag'), ml.ml_getfield(f, 'deltaLoc'), ml.ml_getfield(g, 'deltaMag'), ml.ml_getfield(g, 'deltaLoc'))
    deltaMag = _out_0
    deltaLoc = _out_1
    s = deltafun(funPart, ml.struct('deltaMag', deltaMag, 'deltaLoc', deltaLoc))
    s = ml.ml_dispatch('simplifyDeltas', s)
    return s

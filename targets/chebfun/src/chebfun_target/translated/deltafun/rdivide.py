"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    s = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        s = deltafun()
        return s
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'classicfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'deltafun'))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'classicfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'double'))))))):
        ml.error('CHEBFUN:DELTAFUN:rdivide:rdivide', 'Input can only be a DELTAFUN, a CLASSICFUN or a double')
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) or ml.ml_bool((ml.ml_bool(ml.isa(f, 'classicfun')) and ml.ml_bool(ml.isa(g, 'deltafun')))))):
        if ml.ml_bool(ml.ml_dispatch('anyDelta', g)):
            ml.error('CHEBFUN:DELTAFUN:rdivide:rdivide', 'Division by delta functions is not defined.')
        s = ml.ml_rdivide(f, ml.ml_getfield(g, 'funPart'))
        return s
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'deltafun')) and ml.ml_bool(ml.isa(g, 'double')))):
        s = f
        s = ml.ml_setfield(s, 'funPart', ml.ml_mtimes(ml.ml_mrdivide(1, g), ml.ml_getfield(f, 'funPart')))
        s = ml.ml_setfield(s, 'deltaMag', ml.ml_mtimes(ml.ml_mrdivide(1, g), ml.ml_getfield(s, 'deltaMag')))
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('anyDelta', s))):
            s = ml.ml_getfield(s, 'funPart')
        return s
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'deltafun')) and ml.ml_bool(ml.isa(g, 'classicfun')))):
        g = deltafun(ml.ml_rdivide(1, g), ml.ml_empty(), ml.ml_empty())
        s = ml.ml_times(f, g)
        return s
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'deltafun')) and ml.ml_bool(ml.isa(g, 'deltafun')))):
        if ml.ml_bool(ml.ml_dispatch('anyDelta', g)):
            ml.error('CHEBFUN:DELTAFUN:rdivide:rdivide', 'Division by delta functions is not defined.')
        g = deltafun(ml.ml_rdivide(1, ml.ml_getfield(g, 'funPart')), ml.ml_empty(), ml.ml_empty())
        s = ml.ml_times(f, g)
        return s
    return s

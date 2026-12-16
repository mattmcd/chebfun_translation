"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = singfun()
        return h
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'double'))))))):
        ml.error('CHEBFUN:SINGFUN:times:input', 'Input can only be a singfun, a smoothfun or a double')
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) or ml.ml_bool(ml.isa(f, 'smoothfun')))):
        h = g
        h = ml.ml_setfield(h, 'smoothPart', ml.ml_times(f, ml.ml_getfield(g, 'smoothPart')))
    elif ml.ml_bool((ml.ml_bool(ml.isa(g, 'double')) or ml.ml_bool(ml.isa(g, 'smoothfun')))):
        h = f
        h = ml.ml_setfield(h, 'smoothPart', ml.ml_times(g, ml.ml_getfield(f, 'smoothPart')))
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'singfun')) and ml.ml_bool(ml.isa(g, 'singfun')))):
        h = singfun()
        h = ml.ml_setfield(h, 'smoothPart', ml.ml_times(ml.ml_getfield(f, 'smoothPart'), ml.ml_getfield(g, 'smoothPart')))
        h = ml.ml_setfield(h, 'exponents', ml.ml_add(ml.ml_getfield(f, 'exponents'), ml.ml_getfield(g, 'exponents')))
    h = ml.ml_dispatch('cancelExponents', h)
    h = ml.ml_dispatch('simplify', h)
    if ml.ml_bool(ml.ml_dispatch('issmooth', h)):
        h = ml.ml_getfield(h, 'smoothPart')
    return h

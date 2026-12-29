"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/combine.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def combine(g: Any = _UNSET, h: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'diskfun'))) or ml.ml_bool(ml.ml_not(ml.isa(h, 'diskfun'))))):
        ml.error('CHEBFUN:DISKFUN:combine:unknown', ml.ml_horzcat("Undefined function 'combine' for ", 'input argument of type %s and %s.'), ml.class_(g), ml.class_(h))
    if ml.ml_bool(ml.isempty(g)):
        g = h
        return g
    elif ml.ml_bool(ml.isempty(h)):
        return g
    idpg = ml.ml_getfield(g, 'idxPlus')
    idph = ml.ml_getfield(h, 'idxPlus')
    idmg = ml.ml_getfield(g, 'idxMinus')
    idmh = ml.ml_getfield(h, 'idxMinus')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(idpg))) and ml.ml_bool(ml.ml_not(ml.isempty(idmg))))) or ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(idph))) and ml.ml_bool(ml.ml_not(ml.isempty(idmh))))))):
        ml.error('CHEBFUN:DISKFUN:combine:parity', ml.ml_horzcat('Inputs must have oposite', 'parity. Consider using plus'))
    pivots = ml.ml_vertcat(ml.ml_get(ml.ml_getfield(g, 'pivotValues', False), idpg), ml.ml_get(ml.ml_getfield(h, 'pivotValues', False), idph), ml.ml_get(ml.ml_getfield(g, 'pivotValues', False), idmg), ml.ml_get(ml.ml_getfield(h, 'pivotValues', False), idmh))
    cols = ml.ml_horzcat(ml.ml_get(ml.ml_getfield(g, 'cols', False), ml.ML_COLON, idpg), ml.ml_get(ml.ml_getfield(h, 'cols', False), ml.ML_COLON, idph), ml.ml_get(ml.ml_getfield(g, 'cols', False), ml.ML_COLON, idmg), ml.ml_get(ml.ml_getfield(h, 'cols', False), ml.ML_COLON, idmh))
    rows = ml.ml_horzcat(ml.ml_get(ml.ml_getfield(g, 'rows', False), ml.ML_COLON, idpg), ml.ml_get(ml.ml_getfield(h, 'rows', False), ml.ML_COLON, idph), ml.ml_get(ml.ml_getfield(g, 'rows', False), ml.ML_COLON, idmg), ml.ml_get(ml.ml_getfield(h, 'rows', False), ml.ML_COLON, idmh))
    locations = ml.ml_vertcat(ml.ml_getfield(g, 'pivotLocations'), ml.ml_getfield(h, 'pivotLocations'))
    numPlus = ml.ml_add(ml.length(idpg), ml.length(idph))
    idxPlus = ml.ml_colon(1, numPlus)
    numMinus = ml.ml_add(ml.length(idmg), ml.length(idmh))
    idxMinus = ml.ml_colon(ml.ml_add(numPlus, 1), ml.ml_add(numPlus, numMinus))
    g = ml.ml_setfield(g, 'cols', cols)
    g = ml.ml_setfield(g, 'rows', rows)
    g = ml.ml_setfield(g, 'pivotValues', pivots)
    g = ml.ml_setfield(g, 'pivotLocations', locations)
    g = ml.ml_setfield(g, 'idxPlus', idxPlus)
    g = ml.ml_setfield(g, 'idxMinus', idxMinus)
    g = ml.ml_setfield(g, 'nonZeroPoles', (ml.ml_bool(ml.ml_getfield(g, 'nonZeroPoles')) or ml.ml_bool(ml.ml_getfield(h, 'nonZeroPoles'))))
    return g

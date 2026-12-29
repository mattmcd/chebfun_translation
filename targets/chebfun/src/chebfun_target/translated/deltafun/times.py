"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    h = deltafun()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        return h
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))):
        h = ml.ml_times(g, f)
        return h
    if ml.ml_bool(ml.isa(g, 'double')):
        h = f
        h = ml.ml_setfield(h, 'funPart', ml.ml_mtimes(g, ml.ml_getfield(f, 'funPart')))
        h = ml.ml_setfield(h, 'deltaMag', ml.ml_mtimes(g, ml.ml_getfield(h, 'deltaMag')))
        h = ml.ml_dispatch('simplifyDeltas', h)
        return h
    if ml.ml_bool(ml.isa(g, 'classicfun')):
        g = deltafun(g, ml.ml_empty(), ml.ml_empty())
    if ml.ml_bool(ml.isa(g, 'deltafun')):
        funPart = ml.ml_times(ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'funPart'))
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'deltaLoc')))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(g, 'deltaLoc')))))):
            if ml.ml_bool(ml.ml_not(ml.isempty(deltafun.numIntersect(ml.ml_getfield(f, 'deltaLoc'), ml.ml_getfield(g, 'deltaLoc'))))):
                ml.error('CHEBFUN:DELTAFUN:times:times', 'Delta functions at same points can not be multiplied')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'deltaLoc')))):
            deltaMag1 = funTimesDelta(ml.ml_getfield(g, 'funPart'), ml.ml_getfield(f, 'deltaMag'), ml.ml_getfield(f, 'deltaLoc'))
        else:
            deltaMag1 = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(g, 'deltaLoc')))):
            deltaMag2 = funTimesDelta(ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'deltaMag'), ml.ml_getfield(g, 'deltaLoc'))
        else:
            deltaMag2 = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeDeltas, deltaMag1, ml.ml_getfield(f, 'deltaLoc'), deltaMag2, ml.ml_getfield(g, 'deltaLoc'))
        deltaMag = _out_0
        deltaLoc = _out_1
        h = deltafun(funPart, ml.struct('deltaMag', deltaMag, 'deltaLoc', deltaLoc))
    else:
        ml.error('CHEBFUN:DELTAFUN:times:unknownType', 'unknown argument type')
    h = ml.ml_dispatch('simplifyDeltas', h)
    return h

def funTimesDelta(f: Any = _UNSET, deltaMag: Any = _UNSET, deltaLoc: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    Fd = ml.ml_empty()
    w = ml.ml_empty()
    deltaMag = deltafun.cleanRows(deltaMag)
    n = ml.size(deltaMag, 1)
    m = ml.length(deltaLoc)
    Fd = ml.zeros(n, m)
    fk = f
    for k in ml.ml_iter(ml.ml_colon(1, n)):
        Fd = ml.ml_set_cow(Fd, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(k, 1)), ml.feval(fk, deltaLoc)), k, ml.ML_COLON)
        fk = ml.diff(fk)
    D = ml.zeros(n, m)
    for j in ml.ml_iter(ml.ml_colon(1, m)):
        derivativeCol = ml.ml_get(Fd, ml.ML_COLON, j)
        for i in ml.ml_iter(ml.ml_colon(1, n)):
            w = ml.zeros(i, 1)
            for k in ml.ml_iter(ml.ml_colon(1, i)):
                w = ml.ml_set_cow(w, ml.nchoosek(ml.ml_sub(i, 1), ml.ml_sub(k, 1)), k)
            D = ml.ml_set_cow(D, ml.ml_add(ml.ml_get(D, ml.ml_colon(1, i), j), ml.ml_mtimes(ml.ml_times(w, ml.flipud(ml.ml_get(derivativeCol, ml.ml_colon(1, i)))), ml.ml_get(deltaMag, i, j))), ml.ml_colon(1, i), j)
    return D

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    if s is not _UNSET:
        s = ml.ml_copy(s)
    g = ml.ml_empty()
    data = ml.ml_empty()
    deltaMag = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    dom = domain(f)
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, 2)
    pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(s, 1), a)), tol)):
        s = ml.ml_set_cow(s, a, 1)
    if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(s, ml.ml_end(s, 0, 1)), b)), tol)):
        s = ml.ml_set_cow(s, b, ml.ml_end(s, 0, 1))
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), a)) or ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), b)))) or ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))))):
        ml.error('CHEBFUN:DELTAFUN:restrict:badInterval', 'Not a valid subinterval.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_horzcat(a, b)))))):
        g = f
        return g
    restrictedFunParts = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'funPart'), s)
    if ml.ml_bool(ml.ml_not(ml.iscell(restrictedFunParts))):
        restrictedFunParts = ml.ml_cell((restrictedFunParts,))
    g = ml.cell(1, ml.ml_sub(ml.numel(s), 1))
    numFuns = ml.ml_sub(ml.numel(s), 1)
    for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
        funPart = ml.ml_cell_get(restrictedFunParts, k)
        idx = ml.ml_and(ml.ml_ge(ml.ml_getfield(f, 'deltaLoc'), ml.ml_get(s, k)), ml.ml_le(ml.ml_getfield(f, 'deltaLoc'), ml.ml_get(s, ml.ml_add(k, 1))))
        deltaLoc = ml.ml_get(ml.ml_getfield(f, 'deltaLoc', False), idx)
        deltaMag = ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), ml.ML_COLON, idx)
        if ml.ml_bool(ml.ml_not(ml.isempty(deltaLoc))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(deltaLoc, 1), ml.ml_get(s, k))):
                if ml.ml_bool(ml.ml_ne(k, 1)):
                    deltaMag = ml.ml_set_cow(deltaMag, ml.ml_mrdivide(ml.ml_get(deltaMag, ml.ML_COLON, 1), 2), ml.ML_COLON, 1)
            if ml.ml_bool(ml.ml_eq(ml.ml_get(deltaLoc, ml.ml_end(deltaLoc, 0, 1)), ml.ml_get(s, ml.ml_add(k, 1)))):
                if ml.ml_bool(ml.ml_ne(k, numFuns)):
                    deltaMag = ml.ml_set_cow(deltaMag, ml.ml_mrdivide(ml.ml_get(deltaMag, ml.ML_COLON, ml.ml_end(deltaMag, 1, 2)), 2), ml.ML_COLON, ml.ml_end(deltaMag, 1, 2))
        if ml.ml_bool(ml.isempty(deltaLoc)):
            deltaLoc = ml.ml_empty()
            deltaMag = ml.ml_empty()
        if ml.ml_bool(ml.isempty(deltaLoc)):
            g = ml.ml_cell_set(g, funPart, k)
        else:
            data = ml.ml_setfield(data, 'deltaMag', deltaMag)
            data = ml.ml_setfield(data, 'deltaLoc', deltaLoc)
            g = ml.ml_cell_set(g, deltafun(funPart, data), k)
    if ml.ml_bool(ml.ml_eq(ml.numel(s), 2)):
        g = ml.ml_cell_get(g, 1)
    return g

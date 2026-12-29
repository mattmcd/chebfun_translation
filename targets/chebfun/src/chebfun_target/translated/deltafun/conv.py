"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/conv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    breakPoints = ml.ml_empty()
    data = ml.ml_empty()
    deltaLoc = ml.ml_empty()
    hk = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = deltafun()
        return h
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))):
        deltaMagF = ml.ml_empty()
        deltaLocF = ml.ml_empty()
        funF = f
    else:
        f = ml.ml_dispatch('simplifyDeltas', f)
        if ml.ml_bool(ml.isa(f, 'deltafun')):
            deltaMagF = ml.ml_getfield(f, 'deltaMag')
            deltaLocF = ml.ml_getfield(f, 'deltaLoc')
            funF = ml.ml_getfield(f, 'funPart')
        else:
            deltaMagF = ml.ml_empty()
            deltaLocF = ml.ml_empty()
            funF = f
    if ml.ml_bool(ml.ml_not(ml.isa(g, 'deltafun'))):
        deltaMagG = ml.ml_empty()
        deltaLocG = ml.ml_empty()
        funG = g
    else:
        g = ml.ml_dispatch('simplifyDeltas', g)
        if ml.ml_bool(ml.isa(g, 'deltafun')):
            deltaMagG = ml.ml_getfield(g, 'deltaMag')
            deltaLocG = ml.ml_getfield(g, 'deltaLoc')
            funG = ml.ml_getfield(g, 'funPart')
        else:
            deltaMagG = ml.ml_empty()
            deltaLocG = ml.ml_empty()
            funG = g
    domF = ml.ml_getfield(funF, 'domain')
    domG = ml.ml_getfield(funG, 'domain')
    a = ml.ml_get(domF, 1)
    b = ml.ml_get(domF, ml.ml_end(domF, 0, 1))
    c = ml.ml_get(domG, 1)
    d = ml.ml_get(domG, ml.ml_end(domG, 0, 1))
    pref = chebfunpref()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    h = ml.conv(funF, funG)
    zeroIndices = ml.cellfun((lambda hk: ml.ml_dispatch('iszero', hk)), h)
    h = ml.ml_set_cow(h, ml.ml_empty(), zeroIndices)
    h = convDeltas(deltaMagF, deltaLocF, g, c, d, deltaTol, h)
    h = convDeltas(deltaMagG, deltaLocG, f, a, b, deltaTol, h)
    if ml.ml_bool(ml.isempty(h)):
        h = ml.ml_cell((fun.constructor(0, ml.struct('domain', ml.ml_horzcat(a, b))),))
        return h
    doms = ml.cellfun((lambda hk: ml.ml_getfield(hk, 'domain')), h, 'uniformoutput', 0)
    breakPoints = ml.sort(ml.unique(ml.ml_horzcat(*ml.ml_cell_expand(doms))))
    if ml.ml_bool(ml.any(ml.isinf(breakPoints))):
        tol = ml.ml_mtimes(2, ml.eps)
    else:
        tol = ml.ml_mtimes(ml.ml_mtimes(2, ml.eps), ml.norm(breakPoints, ml.Inf))
    closeBreaks = ml.ml_lt(ml.abs(ml.diff(breakPoints)), tol)
    breakPoints = ml.ml_set_cow(breakPoints, ml.ml_empty(), closeBreaks)
    nFuns = ml.length(h)
    H = ml.ml_cell()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    for k in ml.ml_iter(ml.ml_colon(1, nFuns)):
        hk = ml.ml_cell_get(h, k)
        dom = ml.ml_getfield(hk, 'domain')
        idx1 = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(breakPoints, ml.ml_get(dom, 1))), tol))
        idx2 = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(breakPoints, ml.ml_get(dom, 2))), tol))
        hk = ml.ml_dispatch('changeMap', hk, ml.ml_get(breakPoints, ml.ml_horzcat(idx1, idx2)))
        if ml.ml_bool(ml.isa(hk, 'deltafun')):
            deltaLoc = ml.ml_getfield(hk, 'deltaLoc')
            domk = ml.ml_getfield(hk, 'domain')
            if ml.ml_bool(ml.ml_not(ml.isempty(deltaLoc))):
                if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(deltaLoc, 1), ml.ml_get(domk, 1))), deltaTol)):
                    deltaLoc = ml.ml_set_cow(deltaLoc, ml.ml_get(domk, 1), 1)
                if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(deltaLoc, ml.ml_end(deltaLoc, 0, 1)), ml.ml_get(domk, 2))), deltaTol)):
                    deltaLoc = ml.ml_set_cow(deltaLoc, ml.ml_get(domk, 2), ml.ml_end(deltaLoc, 0, 1))
                hk = ml.ml_setfield(hk, 'deltaLoc', deltaLoc)
        hk = ml.ml_dispatch('restrict', hk, ml.ml_get(breakPoints, ml.ml_colon(idx1, idx2)))
        if ml.ml_bool(ml.ml_not(ml.isa(hk, 'cell'))):
            hk = ml.ml_cell((hk,))
        H = ml.ml_horzcat(H, hk)
    if ml.ml_bool(ml.ml_eq(ml.length(H), ml.ml_sub(ml.length(breakPoints), 1))):
        return h
    nFuns = ml.ml_sub(ml.length(breakPoints), 1)
    h = ml.ml_cell()
    for k in ml.ml_iter(ml.ml_colon(1, nFuns)):
        data = ml.ml_setfield(data, 'domain', ml.ml_get(breakPoints, ml.ml_colon(k, ml.ml_add(k, 1))))
        h = ml.ml_horzcat(h, ml.ml_cell((bndfun(0, data),)))
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(H))):
        hk = ml.ml_cell_get(H, k)
        dom = ml.ml_getfield(hk, 'domain')
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), tol)):
            idx = ml.find(ml.ml_eq(breakPoints, ml.ml_get(dom, 1)))
            h = ml.ml_cell_set(h, ml.ml_add(ml.ml_cell_get(h, idx), hk), idx)
    return h

def convDeltas(deltaMagF: Any = _UNSET, deltaLocF: Any = _UNSET, g: Any = _UNSET, c: Any = _UNSET, d: Any = _UNSET, deltaTol: Any = _UNSET, h: Any = _UNSET) -> Any:
    hij = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, deltaMagF)
    m = _out_0
    n = _out_1
    for i in ml.ml_iter(ml.ml_colon(1, m)):
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_get(deltaMagF, i, j)), deltaTol)):
                hij = ml.ml_mtimes(ml.ml_get(deltaMagF, i, j), ml.ml_dispatch('changeMap', ml.diff(g, ml.ml_sub(i, 1)), ml.ml_add(ml.ml_get(deltaLocF, j), ml.ml_horzcat(c, d))))
                if ml.ml_bool(ml.isa(hij, 'deltafun')):
                    hij = ml.ml_setfield(hij, 'deltaMag', ml.ml_mrdivide(ml.ml_getfield(hij, 'deltaMag'), 2))
                if ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', hij))):
                    h = ml.ml_horzcat(h, ml.ml_cell((hij,)))
    return h

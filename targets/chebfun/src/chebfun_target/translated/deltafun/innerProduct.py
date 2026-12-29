"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def innerProduct(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_not(ml.isa(g, 'deltafun'))):
        g = deltafun(g, ml.ml_empty(), ml.ml_empty())
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))):
        f = deltafun(f, ml.ml_empty(), ml.ml_empty())
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'sameDeltaLocs', f, g)
    fcomIdx = _out_0
    gcomIdx = _out_1
    if ml.ml_bool(ml.any(fcomIdx)):
        fIdx = ml.find(fcomIdx, 1)
        gIdx = ml.find(gcomIdx, 1)
        df = ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), ml.ML_COLON, fIdx)
        dg = ml.ml_get(ml.ml_getfield(g, 'deltaMag', False), ml.ML_COLON, gIdx)
        pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
        df = ml.ml_get(df, ml.find(ml.ml_gt(ml.abs(df), tol), 1))
        dg = ml.ml_get(dg, ml.find(ml.ml_gt(ml.abs(dg), tol), 1))
        out = ml.ml_mtimes(ml.inf, ml.sign(ml.ml_mtimes(df, dg)))
        return out
    funIP = ml.ml_dispatch('innerProduct', ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'funPart'))
    dfIP = deltaInnerProduct(ml.ml_getfield(g, 'funPart'), ml.ml_getfield(f, 'deltaMag'), ml.ml_getfield(f, 'deltaLoc'))
    dgIP = deltaInnerProduct(ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'deltaMag'), ml.ml_getfield(g, 'deltaLoc'))
    out = ml.ml_add(ml.ml_add(funIP, dfIP), dgIP)
    return out

def deltaInnerProduct(g: Any = _UNSET, deltaMag: Any = _UNSET, deltaLoc: Any = _UNSET) -> Any:
    deltaIP = ml.ml_empty()
    G = ml.ml_empty()
    v = ml.ml_empty()
    if ml.ml_bool(ml.isempty(deltaLoc)):
        deltaIP = 0
        return deltaIP
    m = ml.size(deltaMag, 1)
    maxDiffOrder = ml.ml_sub(m, 1)
    G = ml.zeros(m, ml.length(deltaLoc))
    G = ml.ml_set_cow(G, ml.feval(g, deltaLoc), 1, ml.ML_COLON)
    for k in ml.ml_iter(ml.ml_colon(1, maxDiffOrder)):
        g = ml.diff(g)
        G = ml.ml_set_cow(G, ml.feval(g, deltaLoc), ml.ml_add(k, 1), ml.ML_COLON)
    deltaIP = 0
    v = ml.ones(ml.ml_add(maxDiffOrder, 1), 1)
    v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(deltaLoc))):
        ipk = ml.ml_mtimes(ml.ml_transpose(ml.ml_times(v, ml.ml_get(deltaMag, ml.ML_COLON, k))), ml.ml_get(G, ml.ML_COLON, k))
        deltaIP = ml.ml_add(deltaIP, ipk)
    return deltaIP

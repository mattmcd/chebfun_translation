"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    data = ml.ml_empty()
    deltaMag = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = deltafun()
        return g
    deltaMag = ml.ml_getfield(f, 'deltaMag')
    deltaLoc = ml.ml_getfield(f, 'deltaLoc')
    pref = chebfunpref()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    if ml.ml_bool(ml.ml_not(ml.ml_dispatch('anyDelta', f))):
        g = ml.cumsum(ml.ml_getfield(f, 'funPart'))
    else:
        f = ml.ml_dispatch('simplifyDeltas', f)
        idx = ml.ml_ge(ml.abs(ml.ml_get(deltaMag, 1, ml.ML_COLON)), deltaTol)
        jumpLocs = ml.ml_get(deltaLoc, idx)
        jumpVals = ml.ml_get(deltaMag, 1, idx)
        if ml.ml_bool(ml.ml_gt(ml.size(deltaMag, 1), 1)):
            deltaMag = ml.ml_get(deltaMag, ml.ml_colon(2, ml.ml_end(deltaMag, 0, 2)), ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.cleanColumns, deltaMag, deltaLoc)
            deltaMag = _out_0
            deltaLoc = _out_1
        else:
            deltaMag = ml.ml_empty()
            deltaLoc = ml.ml_empty()
        if ml.ml_bool(ml.isempty(jumpLocs)):
            if ml.ml_bool((ml.ml_bool(ml.isempty(deltaMag)) or ml.ml_bool(ml.isempty(deltaLoc)))):
                g = ml.cumsum(ml.ml_getfield(f, 'funPart'))
            else:
                g = deltafun(ml.cumsum(ml.ml_getfield(f, 'funPart')), ml.struct('deltaMag', deltaMag, 'deltaLoc', deltaLoc))
            return g
        else:
            dom = ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'domain')
            if ml.ml_bool(ml.ml_gt(ml.ml_get(jumpLocs, 1), ml.ml_get(dom, 1))):
                deltaLeft = 0
                jumpVals = ml.ml_horzcat(0, jumpVals)
            else:
                deltaLeft = 1
            if ml.ml_bool(ml.ml_lt(ml.ml_get(jumpLocs, ml.ml_end(jumpLocs, 0, 1)), ml.ml_get(dom, 2))):
                deltaRight = 0
                jumpVals = ml.ml_horzcat(jumpVals, 0)
            else:
                deltaRight = 1
            nJumps = ml.length(jumpLocs)
            p1 = (ml.ml_bool(ml.ml_eq(nJumps, 1)) and ml.ml_bool(deltaLeft))
            p2 = (ml.ml_bool(ml.ml_eq(nJumps, 1)) and ml.ml_bool(deltaRight))
            p3 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(nJumps, 2)) and ml.ml_bool(deltaLeft))) and ml.ml_bool(deltaRight))
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(p1) or ml.ml_bool(p2))) or ml.ml_bool(p3))):
                s = ml.ml_add(ml.cumsum(ml.ml_getfield(f, 'funPart')), ml.ml_get(jumpVals, 1))
                if ml.ml_bool((ml.ml_bool(ml.isempty(deltaLoc)) or ml.ml_bool(ml.isempty(deltaMag)))):
                    g = s
                else:
                    g = deltafun(s, deltaMag, deltaLoc)
                return g
            breakPts = ml.sort(ml.union(ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'domain'), jumpLocs))
            funParts = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'funPart'), breakPts)
            nfuns = ml.numel(funParts)
            g = ml.cell(1, nfuns)
            prevFunVal = 0
            for k in ml.ml_iter(ml.ml_colon(1, nfuns)):
                fk = ml.ml_add(ml.ml_add(ml.cumsum(ml.ml_cell_get(funParts, k)), ml.ml_get(jumpVals, k)), prevFunVal)
                domk = ml.ml_getfield(fk, 'domain')
                prevFunVal = ml.feval(fk, ml.ml_get(domk, ml.ml_end(domk, 0, 1)))
                idx = ml.ml_and(ml.ml_ge(deltaLoc, ml.ml_get(domk, 1)), ml.ml_le(deltaLoc, ml.ml_get(domk, 2)))
                lk = ml.ml_get(deltaLoc, idx)
                if ml.ml_bool(ml.any(idx)):
                    if ml.ml_bool((ml.ml_bool(ml.ml_le(k, ml.ml_sub(nfuns, 1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(lk, ml.ml_end(lk, 0, 1)), ml.ml_get(domk, 2))))):
                        lastIdx = ml.find(idx, 1, 'last')
                        deltaMag = ml.ml_set_cow(deltaMag, ml.ml_mrdivide(ml.ml_get(deltaMag, ml.ML_COLON, lastIdx), 2), ml.ML_COLON, lastIdx)
                    mk = ml.ml_get(deltaMag, ml.ML_COLON, idx)
                    data = ml.ml_setfield(data, 'deltaMag', mk)
                    data = ml.ml_setfield(data, 'deltaLoc', lk)
                    g = ml.ml_cell_set(g, deltafun(fk, data), k)
                else:
                    g = ml.ml_cell_set(g, fk, k)
    return g

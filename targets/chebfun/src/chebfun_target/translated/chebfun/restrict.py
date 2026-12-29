"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(F: Any = _UNSET, newDomain: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'tweakDomain', F, newDomain)
    F = _out_0
    newDomain = _out_1
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, columnRestrict(ml.ml_get(F, k), newDomain), k)
    return F

def columnRestrict(f: Any = _UNSET, newDomain: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if newDomain is not _UNSET:
        newDomain = ml.ml_copy(newDomain)
    funs = ml.ml_empty()
    locB = ml.ml_empty()
    newFuns = ml.ml_empty()
    newPointValues = ml.ml_empty()
    oldDomain = ml.ml_empty()
    pointValues = ml.ml_empty()
    newDomain = ml.ml_set_cow(newDomain, ml.ml_empty(), ml.ml_horzcat(ml.false, ml.ml_not(ml.diff(newDomain))))
    if ml.ml_bool(ml.isempty(f)):
        return f
    elif ml.ml_bool((ml.ml_bool(ml.isempty(newDomain)) or ml.ml_bool(ml.ml_eq(ml.numel(newDomain), 1)))):
        f = chebfun()
        return f
    if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
        f = chebfun(f)
    oldDomain = ml.ml_getfield(f, 'domain')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(newDomain), 2)) and ml.ml_bool(ml.ml_dispatch('domainCheck', f, ml.ml_get(newDomain, ml.ml_horzcat(1, ml.ml_end(newDomain, 0, 1))))))):
        return f
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(newDomain, 1), ml.ml_get(oldDomain, 1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(newDomain, ml.ml_end(newDomain, 0, 1)), ml.ml_get(oldDomain, ml.ml_end(oldDomain, 0, 1)))))) or ml.ml_bool(ml.any(ml.ml_lt(ml.diff(newDomain), 0))))):
        ml.error('CHEBFUN:CHEBFUN:restrict:subdom', 'Not a valid subdomain.')
    funs = ml.ml_getfield(f, 'funs')
    pointValues = ml.ml_getfield(f, 'pointValues')
    discardIntsLeft = ml.ml_lt(ml.ml_get(oldDomain, ml.ml_colon(2, ml.ml_end(oldDomain, 0, 1))), ml.ml_get(newDomain, 1))
    oldDomain = ml.ml_set_cow(oldDomain, ml.ml_empty(), ml.ml_horzcat(discardIntsLeft, ml.false))
    funs = ml.ml_set_cow(funs, ml.ml_empty(), discardIntsLeft)
    pointValues = ml.ml_set_cow(pointValues, ml.ml_empty(), ml.ml_horzcat(discardIntsLeft, ml.false), ml.ML_COLON, ml.ML_COLON)
    discardIntsRright = ml.ml_gt(ml.ml_get(oldDomain, ml.ml_colon(1, ml.ml_sub(ml.ml_end(oldDomain, 0, 1), 1))), ml.ml_get(newDomain, ml.ml_end(newDomain, 0, 1)))
    oldDomain = ml.ml_set_cow(oldDomain, ml.ml_empty(), ml.ml_horzcat(ml.false, discardIntsRright))
    funs = ml.ml_set_cow(funs, ml.ml_empty(), discardIntsRright)
    pointValues = ml.ml_set_cow(pointValues, ml.ml_empty(), ml.ml_horzcat(ml.false, discardIntsRright), ml.ML_COLON, ml.ML_COLON)
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_get(oldDomain, ml.ml_colon(2, ml.ml_sub(ml.ml_end(oldDomain, 0, 1), 1)))))):
        newDomain = ml.union(ml.ml_get(oldDomain, ml.ml_colon(2, ml.ml_sub(ml.ml_end(oldDomain, 0, 1), 1))), newDomain)
    numFuns = ml.numel(funs)
    newFuns = ml.cell(1, ml.ml_sub(ml.numel(newDomain), 1))
    l = 0
    for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
        subsIdx = ml.ml_and(ml.ml_ge(newDomain, ml.ml_get(oldDomain, k)), ml.ml_le(newDomain, ml.ml_get(oldDomain, ml.ml_add(k, 1))))
        if ml.ml_bool(ml.ml_eq(ml.sum(subsIdx), 2)):
            newFuns = ml.ml_cell_set(newFuns, ml.ml_dispatch('restrict', ml.ml_cell_get(funs, k), ml.ml_get(newDomain, subsIdx)), ml.ml_add(l, 1))
            l = ml.ml_add(l, 1)
        else:
            numSubs = ml.ml_sub(ml.sum(subsIdx), 1)
            if ml.ml_bool(ml.ml_gt(numSubs, 0)):
                newFuns = ml.ml_set_cow(newFuns, ml.ml_dispatch('restrict', ml.ml_cell_get(funs, k), ml.ml_get(newDomain, subsIdx)), ml.ml_add(l, ml.ml_colon(1, numSubs)))
                l = ml.ml_add(l, numSubs)
    newPointValues = chebfun.getValuesAtBreakpoints(newFuns)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, oldDomain, newDomain)
    mask = _out_0
    locB = _out_1
    locB = ml.ml_set_cow(locB, ml.ml_empty(), ml.ml_not(ml.logical(locB)))
    newPointValues = ml.ml_set_cow(newPointValues, ml.ml_get(pointValues, mask, ml.ML_COLON), locB, ml.ML_COLON)
    f = ml.ml_setfield(f, 'domain', newDomain)
    f = ml.ml_setfield(f, 'funs', newFuns)
    f = ml.ml_setfield(f, 'pointValues', newPointValues)
    return f

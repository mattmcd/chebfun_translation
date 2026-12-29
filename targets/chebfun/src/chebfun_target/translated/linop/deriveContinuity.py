"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/deriveContinuity.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deriveContinuity(L: Any = _UNSET, dom: Any = _UNSET, makePeriodic: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (L, dom, makePeriodic) if _a is not _UNSET])
    if L is not _UNSET:
        L = ml.ml_copy(L)
    B = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        makePeriodic = ml.false
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            dom = ml.ml_empty()
    dom = domain.merge(dom, ml.ml_getfield(L, 'domain'))
    diffOrd = ml.ml_getfield(L, 'diffOrder')
    diffOrd = ml.max(diffOrd, ml.ml_empty(), 1)
    cont = ml.ml_getfield(L, 'continuity')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.ml_not(makePeriodic)))):
        left = ml.ml_get(dom, ml.ml_colon(2, ml.ml_sub(ml.ml_end(dom, 0, 1), 1)))
        left = ml.setdiff(left, ml.ml_getfield(L, 'hasGivenJumpsAt'))
        right = left
    else:
        left = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
        right = ml.ml_get(dom, 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.max(diffOrd), 0)) and ml.ml_bool(ml.ml_not(ml.isempty(left))))):
        C = domainContinuity(dom, ml.ml_sub(ml.max(diffOrd), 1), left, right)
        z = functionalBlock.zero(dom)
        Z = ml.ml_cell()
        for var in ml.ml_iter(ml.ml_colon(1, ml.length(diffOrd))):
            if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(diffOrd, var))) or ml.ml_bool(ml.ml_eq(ml.ml_get(diffOrd, var), 0)))):
                Z = ml.ml_horzcat(Z, 0)
            else:
                Z = ml.ml_horzcat(Z, z)
        for var in ml.ml_iter(ml.ml_colon(1, ml.length(diffOrd))):
            if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(diffOrd, var))) or ml.ml_bool(ml.ml_eq(ml.ml_get(diffOrd, var), 0)))):
                continue
            B = Z
            for m in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(ml.ml_get(diffOrd, var), 1))):
                for k in ml.ml_iter(ml.ml_colon(1, ml.length(left))):
                    B = ml.ml_set_cow(B, ml.ml_cell_get(C, ml.ml_add(m, 1), k), var)
                    cont = cont.append(B, 0)
    L = ml.ml_setfield(L, 'continuity', cont)
    return L

def domainContinuity(dom: Any = _UNSET, maxorder: Any = _UNSET, left: Any = _UNSET, right: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    numIntervals = ml.length(left)
    C = ml.cell(ml.ml_add(maxorder, 1), numIntervals)
    for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
        C = ml.ml_cell_set(C, ml.ml_sub(functionalBlock.feval(ml.ml_get(left, k), dom, ml.ml_neg(1)), functionalBlock.feval(ml.ml_get(right, k), dom, ml.ml_pos(1))), 1, k)
    for m in ml.ml_iter(ml.ml_colon(1, maxorder)):
        Dm = operatorBlock.diff(dom, m)
        Dm_rep = ml.repmat(ml.ml_cell((Dm,)), 1, numIntervals)
        C = ml.ml_set_cow(C, ml.cellfun(ml.ml_mtimes, ml.ml_get(C, 1, ml.ML_COLON), Dm_rep, 'uniformOutput', ml.false), ml.ml_add(m, 1), ml.ML_COLON)
    return C

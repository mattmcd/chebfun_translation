"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/fitBCs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fitBCs(L: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    if prefs is not _UNSET:
        prefs = ml.ml_copy(prefs)
    u0 = ml.ml_empty()
    B = ml.ml_empty()
    b = ml.ml_empty()
    disc = ml.ml_empty()
    polyDegree = ml.ml_empty()
    tmpDisc = ml.ml_empty()
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc2)
    dom = ml.ml_getfield(L, 'domain')
    numInts = ml.ml_sub(ml.length(dom), 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(numInts, 1)) and ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'continuity'))))):
        L = ml.ml_dispatch('deriveContinuity', L, dom)
    numVar = ml.size(L, 2)
    isFun = ml.ml_dispatch('isFunVariable', L)
    if ml.ml_bool(ml.all(ml.all(ml.ml_getfield(L, 'isNotDiffOrInt')))):
        zeroFun = chebfun((lambda x: ml.ml_mtimes(0, x)), dom)
        u0 = chebmatrix(ml.repmat(ml.ml_cell((zeroFun,)), numVar, 1))
        return u0
    polyDegree = ml.zeros(1, numVar)
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'functional')))):
        polyDegree = ml.ml_add(polyDegree, ml.sum(ml.ml_not(ml.ml_dispatch('iszero', ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'functional'))), 1))
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'functional')))):
        polyDegree = ml.max(polyDegree, ml.ml_sub(ml.max(ml.ml_getfield(L, 'diffOrder'), ml.ml_empty(), 1), 1))
    polyDegree = ml.ml_set_cow(polyDegree, 1, ml.ml_not(isFun))
    polyDegree = ml.max(polyDegree, 1)
    discType = ml.ml_getfield(prefs, 'discretization')
    dim = ml.zeros(1, numInts)
    B = 0
    dimCounter = 0
    dimCounterMax = 5
    while ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.rank(B), ml.size(B, 1))) and ml.ml_bool(ml.ml_lt(dimCounter, dimCounterMax)))):
        disc = ml.ml_get(discType, L, dim)
        disc = ml.ml_setfield(disc, 'dimAdjust', polyDegree)
        B = ml.ml_dispatch('getConstraints', disc)
        b = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'constraint')))):
            b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'values'), b)
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'continuity')))):
            b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'values'), b)
        idx = ml.ml_not(ml.any(B, 2))
        B = ml.ml_set_cow(B, ml.ml_empty(), idx, ml.ML_COLON)
        b = ml.ml_set_cow(b, ml.ml_empty(), idx)
        dim = ml.ml_add(dim, 1)
        dimCounter = ml.ml_add(dimCounter, 1)
    if ml.ml_bool(ml.ml_eq(dimCounter, dimCounterMax)):
        zeroFun = chebfun(0, dom)
        u0 = ml.cell(numVar, 1)
        for k in ml.ml_iter(ml.ml_colon(1, numVar)):
            if ml.ml_bool(ml.ml_get(isFun, k)):
                u0 = ml.ml_cell_set(u0, zeroFun, k)
            else:
                u0 = ml.ml_cell_set(u0, 0, k)
        u0 = chebmatrix(u0)
        ml.warning('CHEBFUN:LINOP:fitBCs:failure', 'Unable to construct a suitable initial guess. Using a zero guess.')
        return u0
    u0disc = ml.ml_mldivide(B, ml.ml_neg(b))
    u0disc = mypartition(disc, u0disc, polyDegree)
    u0 = ml.cell(ml.numel(u0disc), 1)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(u0))):
        tmpDisc = disc
        if ml.ml_bool(ml.ml_get(isFun, k)):
            tmpDisc = ml.ml_setfield(tmpDisc, 'dimension', ml.ml_add(ml.ml_getfield(tmpDisc, 'dimension'), ml.ml_get(polyDegree, k)))
        u0 = ml.ml_cell_set(u0, ml.ml_dispatch('toFunctionIn', tmpDisc, ml.ml_cell_get(u0disc, k)), k)
    u0 = chebmatrix(u0)
    return u0

def mypartition(disc: Any = _UNSET, values: Any = _UNSET, dimAdjust: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, values, dimAdjust) if _a is not _UNSET])
    u = ml.ml_empty()
    m = ml.ml_empty()
    if ml.ml_bool(ml.isempty(values)):
        u = values
        return u
    isFun = ml.ml_dispatch('isFunVariable', ml.ml_getfield(disc, 'source'))
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dimAdjust = ml.zeros(ml.size(isFun))
    m = ml.ones(ml.size(isFun))
    m = ml.ml_set_cow(m, ml.ml_add(ml.sum(ml.ml_getfield(disc, 'dimension')), ml.ml_mtimes(ml.ml_get(dimAdjust, isFun), ml.ml_getfield(disc, 'numIntervals'))), isFun)
    u = ml.mat2cell(values, m, ml.size(values, 2))
    return u

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/findSingOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def findSingOrder(op: Any = _UNSET, singEnd: Any = _UNSET) -> Any:
    singOrder = ml.ml_empty()
    poleBound = ml.ml_neg(singfun.findPoleOrder(op, singEnd))
    x = ml.ml_mtimes(ml.eps, ml.ml_ctranspose(ml.ml_colon(11, 2, ml.ml_neg(1))))
    if ml.ml_bool(ml.strcmpi(singEnd, 'right')):
        fvalsRight = ml.ml_get(op, ml.ml_sub(1, x))
        singOrder = singOrderFinder(fvalsRight, x, poleBound)
    elif ml.ml_bool(ml.strcmpi(singEnd, 'left')):
        fvalsLeft = ml.ml_get(op, ml.ml_add(ml.ml_neg(1), x))
        singOrder = singOrderFinder(fvalsLeft, x, poleBound)
    else:
        ml.error('CHEBFUN:SINGFUN:findSingOrder:unknownPref', 'Blowup preference "%s" unknown.', singEnd)
    singOrder = ml.ml_neg(singOrder)
    if ml.ml_bool(ml.ml_ge(singOrder, 1)):
        singOrder = 0
    return singOrder

def singOrderFinder(fvals: Any = _UNSET, x: Any = _UNSET, poleBound: Any = _UNSET) -> Any:
    singOrder = ml.ml_empty()
    singOrder = ml.ml_sub(poleBound, 1)
    n = 11
    exponentGrid = ml.linspace(ml.ml_sub(poleBound, 1), poleBound, n)
    absFvals = ml.abs(fvals)
    nIter = 0
    tol = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'exponentTol')
    maxIter = 100
    while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(exponentGrid, ml.ml_end(exponentGrid, 0, 1)), ml.ml_get(exponentGrid, 1))), tol)) and ml.ml_bool(ml.ml_le(nIter, maxIter)))):
        k = 1
        smoothVals = ml.ml_times(absFvals, ml.ml_power(x, ml.ml_get(exponentGrid, k)))
        while ml.ml_bool((ml.ml_bool(ml.all(ml.ml_gt(ml.diff(ml.diff(smoothVals)), 0))) and ml.ml_bool(ml.ml_lt(k, n)))):
            k = ml.ml_add(k, 1)
            smoothVals = ml.ml_times(absFvals, ml.ml_power(x, ml.ml_get(exponentGrid, k)))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(k, n)) and ml.ml_bool(ml.all(ml.ml_gt(ml.diff(ml.diff(smoothVals)), 0))))):
            singOrder = ml.ml_get(exponentGrid, n)
            return singOrder
        else:
            singOrder = ml.ml_get(exponentGrid, k)
            if ml.ml_bool(ml.ml_eq(k, 1)):
                return singOrder
            else:
                exponentGrid = ml.linspace(ml.ml_get(exponentGrid, ml.ml_sub(k, 1)), ml.ml_get(exponentGrid, k), n)
                nIter = ml.ml_add(nIter, 1)
    return singOrder

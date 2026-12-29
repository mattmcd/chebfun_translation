"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/findPoleOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def findPoleOrder(op: Any = _UNSET, singEnd: Any = _UNSET) -> Any:
    poleOrder = ml.ml_empty()
    x = ml.ml_power(10, ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(1), ml.ml_neg(15), ml.ml_neg(1))))
    if ml.ml_bool(ml.strcmpi(singEnd, 'right')):
        fvalsRight = ml.ml_get(op, ml.ml_sub(1, x))
        poleOrder = poleOrderFinder(fvalsRight, x)
    elif ml.ml_bool(ml.strcmpi(singEnd, 'left')):
        fvalsLeft = ml.ml_get(op, ml.ml_add(ml.ml_neg(1), x))
        poleOrder = poleOrderFinder(fvalsLeft, x)
    else:
        ml.error('CHEBFUN:SINGFUN:findPoleOrder:unknownPref', 'Blowup preference "%s" unknown.', singEnd)
    poleOrder = ml.ml_neg(poleOrder)
    return poleOrder

def poleOrderFinder(fvals: Any = _UNSET, x: Any = _UNSET) -> Any:
    if x is not _UNSET:
        x = ml.ml_copy(x)
    poleOrder = ml.ml_empty()
    smoothVals = ml.ml_empty()
    smoothVals = ml.abs(fvals)
    ind = ml.isinf(smoothVals)
    smoothVals = ml.ml_set_cow(smoothVals, ml.ml_empty(), ind)
    x = ml.ml_set_cow(x, ml.ml_empty(), ind)
    if ml.ml_bool(ml.any(ml.isinf(smoothVals))):
        ml.error('CHEBFUN:SINGFUN:findPoleOrder:infEval', 'Function returned inf value.')
    if ml.ml_bool(ml.any(ml.isnan(smoothVals))):
        ml.error('CHEBFUN:SINGFUN:findPoleOrder:nanEval', 'Function returned NaN value.')
    testRatio = 1.01
    maxPoleOrder = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'maxPoleOrder')
    poleOrder = 0
    while ml.ml_bool((ml.ml_bool(ml.all(ml.ml_gt(ml.ml_rdivide(ml.ml_get(smoothVals, ml.ml_colon(2, ml.ml_end(smoothVals, 0, 1))), ml.ml_get(smoothVals, ml.ml_colon(1, ml.ml_sub(ml.ml_end(smoothVals, 0, 1), 1)))), testRatio))) and ml.ml_bool(ml.ml_le(poleOrder, maxPoleOrder)))):
        poleOrder = ml.ml_add(poleOrder, 1)
        smoothVals = ml.ml_times(smoothVals, x)
    if ml.ml_bool(ml.ml_gt(poleOrder, maxPoleOrder)):
        ml.error('CHEBFUN:SINGFUN:findPoleOrder:fail', 'Pole order exceeds limit for maximum pole order.')
    return poleOrder

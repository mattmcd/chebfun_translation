"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/whichInterval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def whichInterval(dom: Any = _UNSET, x: Any = _UNSET, direction: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (dom, x, direction) if _a is not _UNSET])
    indx = ml.ml_empty()
    numInts = ml.ml_sub(ml.numel(dom), 1)
    xReal = ml.real(x)
    indx = ml.ml_nan(ml.size(x))
    indx = ml.ml_set_cow(indx, ml.ml_neg(ml.inf), ml.ml_lt(xReal, ml.ml_get(dom, 1)))
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) and ml.ml_bool(ml.ml_gt(direction, 0)))):
        mygt = (lambda x, y: ml.ml_ge(x, y))
        mylt = (lambda x, y: ml.ml_lt(x, y))
    else:
        mygt = (lambda x, y: ml.ml_gt(x, y))
        mylt = (lambda x, y: ml.ml_le(x, y))
    indx = ml.ml_set_cow(indx, 1, ml.ml_eq(xReal, ml.ml_get(dom, 1)))
    for j in ml.ml_iter(ml.ml_colon(1, numInts)):
        indx = ml.ml_set_cow(indx, j, ml.ml_and(ml.ml_get(mygt, xReal, ml.ml_get(dom, j)), ml.ml_get(mylt, xReal, ml.ml_get(dom, ml.ml_add(j, 1)))))
    indx = ml.ml_set_cow(indx, numInts, ml.ml_eq(xReal, ml.ml_get(dom, ml.ml_end(dom, 0, 1))))
    indx = ml.ml_set_cow(indx, ml.inf, ml.ml_gt(xReal, ml.ml_get(dom, ml.ml_end(dom, 0, 1))))
    return indx

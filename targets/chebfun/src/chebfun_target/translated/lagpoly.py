"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/lagpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lagpoly(n: Any = _UNSET, alp: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, alp) if _a is not _UNSET])
    L = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        alp = 0
    dom = ml.ml_horzcat(0, ml.inf)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(alp))) or ml.ml_bool(ml.ml_not(ml.isreal(alp))))):
        ml.error('CHEBFUN:chebfun:lapoly:alp', 'ALP must be a real-valued scalar')
    x = chebfun((lambda x: x), dom)
    L = chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), dom)
    L = ml.ml_horzcat(L, chebfun((lambda alp=alp: (lambda x: ml.ml_sub(ml.ml_add(1, alp), x)))(), dom))
    for k in ml.ml_iter(ml.ml_colon(2, ml.max(n))):
        Lk = ml.ml_sub(ml.ml_times(ml.ml_add(2, ml.ml_mrdivide(ml.ml_sub(ml.ml_sub(alp, 1), x), k)), ml.ml_get(L, ml.ML_COLON, k)), ml.ml_mtimes(ml.ml_add(1, ml.ml_mrdivide(ml.ml_sub(alp, 1), k)), ml.ml_get(L, ml.ML_COLON, ml.ml_sub(k, 1))))
        L = ml.ml_horzcat(L, Lk)
    L = ml.ml_get(L, ml.ML_COLON, ml.ml_add(n, 1))
    return L

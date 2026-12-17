"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/chebfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_cls_chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfun(A: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.size(A), 1)))):
        ml.error('CHEBFUN:CHEBMATRIX:chebfun:badInput', 'Only a row or column CHEBMATRIX can be converted to CHEBFUN.')
    cls = ml.ml_dispatch('blockClasses', A)
    isFun = ml.strcmp('chebfun', cls)
    isVal = ml.strcmp('double', cls)
    f = ml.ml_empty()
    for n in ml.ml_iter(ml.ml_colon(1, ml.length(ml.ml_getfield(A, 'blocks')))):
        if ml.ml_bool(ml.ml_get(isFun, n)):
            f = ml.ml_horzcat(f, ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), n))
        elif ml.ml_bool(ml.ml_get(isVal, n)):
            f = ml.ml_horzcat(f, ml.ml_dispatch('chebfun', ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), n), ml.ml_getfield(A, 'domain')))
        else:
            ml.error('CHEBFUN:CHEBMATRIX:chebfun:cannotConvert', 'Cannot convert element %i to a CHEBFUN.', n)
    return f

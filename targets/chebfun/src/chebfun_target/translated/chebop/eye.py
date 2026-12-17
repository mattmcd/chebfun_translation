"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/eye.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def eye(A: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(A)):
        I = chebop((lambda u: u))
        return I
    else:
        I = chebop(ml.ml_getfield(A, 'domain'))
    funArgs = ml.ml_dispatch('getFunArgs', A)
    if ml.ml_bool(ml.isempty(funArgs)):
        funArgs = 'u'
    idx = ml.strfind(funArgs, ',')
    if ml.ml_bool(ml.isempty(idx)):
        opStr = funArgs
    elif ml.ml_bool(ml.ml_eq(ml.numel(idx), 1)):
        args = funArgs
        opStr = ml.ml_get(args, ml.ml_colon(ml.ml_add(idx, 1), ml.ml_end(args, 0, 1)))
    else:
        args = funArgs
        opStr = ml.ml_horzcat(ml.ml_get(args, ml.ml_colon(ml.ml_add(ml.ml_get(idx, ml.ml_end(idx, 0, 1)), 1), ml.ml_end(args, 0, 1))), ']')
        for k in ml.ml_iter(ml.ml_colon(ml.numel(idx), 2, ml.ml_neg(1))):
            opStr = ml.ml_horzcat(ml.ml_get(args, ml.ml_colon(ml.ml_add(ml.ml_get(idx, ml.ml_sub(k, 1)), 1), ml.ml_sub(ml.ml_get(idx, k), 1))), ';', opStr)
        opStr = ml.ml_horzcat('[', opStr)
    I = ml.ml_setfield(I, 'op', ml.eval(ml.ml_horzcat('@(', funArgs, ') ', opStr)))
    return I

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebpolyval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpolyval(p: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isnumeric(p))):
        ml.error('CHEBFUN:chebpolyval:firstArg', 'First input argument must be a vector or a matrix.')
    p = ml.flipud(p)
    if ml.ml_bool(ml.isnumeric(x)):
        f = chebtech2(ml.ml_cell((ml.ml_empty(), p)))
        y = ml.feval(f, x)
    else:
        if ml.ml_bool(ml.min(ml.ml_gt(ml.size(x), 1))):
            ml.error('CHEBFUN:chebpolyval:columnInput', 'For non-numeric types CHEBPOLYVAL supports only scalar-valued X.')
        isTransposed = ml.get(x, 'isTransposed')
        if ml.ml_bool(isTransposed):
            x = ml.ml_transpose(x)
        y = ml.ml_empty()
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(p, 2))):
            y = ml.ml_horzcat(y, chebtech.clenshaw(x, ml.ml_get(p, ml.ML_COLON, k)))
        if ml.ml_bool(isTransposed):
            y = ml.ml_transpose(y)
    return y

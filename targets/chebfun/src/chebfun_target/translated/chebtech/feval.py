"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        y = ml.ml_empty()
        return y
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    n = _out_0
    m = _out_1
    sizex = ml.size(x)
    ndimsx = ml.ndims(x)
    x = ml.ml_get(x, ml.ML_COLON)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool(ml.ml_gt(ndimsx, 2)))):
        ml.error('CHEBFUN:CHEBTECH:feval:evalArrayAtNDArray', ml.ml_horzcat('Evaluation of a CHEBTECH with more than one column at inputs ', 'with more than two dimensions is not supported.'))
    if ml.ml_bool((ml.ml_bool(ml.ml_le(n, 4000)) or ml.ml_bool(ml.ml_le(ml.numel(x), 4000)))):
        y = f.clenshaw(x, ml.ml_getfield(f, 'coeffs'))
    else:
        y = chebfun.ndct(x, ml.ml_getfield(f, 'coeffs'))
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_gt(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        y = ml.reshape(y, sizex)
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        y = ml.reshape(y, ml.ml_get(sizex, 1), ml.ml_mrdivide(ml.ml_mtimes(m, ml.numel(x)), ml.ml_get(sizex, 1)))
    return y

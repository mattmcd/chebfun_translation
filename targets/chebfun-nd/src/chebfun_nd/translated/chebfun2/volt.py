"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/volt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def volt(K: Any = _UNSET, v: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(K, 'chebfun2'))):
        ml.error('CHEBFUN:CHEBFUN2:volt:input', 'First argument must be a CHEBFUN2.')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', K)
    cols = _out_0
    D = _out_1
    rows = _out_2
    dom = ml.ml_getfield(K, 'domain')
    if ml.ml_bool(ml.isa(v, 'function_handle')):
        v = chebfun(v, ml.ml_get(dom, ml.ml_colon(3, 4)))
    if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', cols, v))):
        ml.error('CHEBFUN:CHEBFUN2:volt:domainMismatch', 'Domain of CHEBFUN and CHEBFUN2 kernel do not match.')
    RR = ml.ml_mtimes(rows, D)
    f = chebfun(0, ml.ml_get(dom, ml.ml_colon(1, 2)))
    for jj in ml.ml_iter(ml.ml_colon(ml.length(K), 1, ml.ml_neg(1))):
        CC = ml.cumsum(ml.ml_times(v, ml.ml_get(cols, ml.ML_COLON, jj)))
        f = ml.ml_add(f, ml.ml_times(CC, ml.ml_get(RR, ml.ML_COLON, jj)))
    f = ml.ml_transpose(f)
    return f

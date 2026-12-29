"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/fred.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fred(K: Any = _UNSET, v: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(K)):
        return f
    dom = ml.ml_getfield(K, 'domain')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', K)
    cols = _out_0
    D = _out_1
    rows = _out_2
    if ml.ml_bool(ml.isa(v, 'function_handle')):
        v = chebfun(v, ml.ml_get(dom, ml.ml_colon(3, 4)))
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', v, cols))):
            ml.error('CHEBFUN:CHEBFUN2:fred:domainMismatch', 'Domain of CHEBFUN and CHEBFUN2 kernel do not match')
    cols = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(cols), v))
    f = ml.ml_mtimes(ml.ml_mtimes(cols, D), ml.ml_transpose(rows))
    return f

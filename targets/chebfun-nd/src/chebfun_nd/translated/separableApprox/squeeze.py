"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/squeeze.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def squeeze(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = chebfun()
        return g
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    D = _out_1
    rows = _out_2
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_eq(ml.rank(f), 1)):
        cols = ml.ml_dispatch('simplify', cols, ml.ml_empty(), 'globaltol')
        rows = ml.ml_dispatch('simplify', rows, ml.ml_empty(), 'globaltol')
        if ml.ml_bool(ml.ml_eq(ml.length(cols), 1)):
            g = ml.ml_mtimes(ml.ml_mtimes(ml.mean(cols), D), ml.ml_transpose(rows))
            newdomain = ml.ml_get(dom, ml.ml_colon(1, 2))
        elif ml.ml_bool(ml.ml_eq(ml.length(rows), 1)):
            g = ml.ml_mtimes(ml.ml_mtimes(cols, D), ml.mean(rows))
            newdomain = ml.ml_get(dom, ml.ml_colon(3, 4))
        else:
            g = f
        if ml.ml_bool(ml.isa(g, 'double')):
            g = chebfun(g, newdomain)
    else:
        g = f
    if ml.ml_bool(ml.isa(g, 'chebfun')):
        g = ml.ml_dispatch('simplify', g, ml.ml_empty(), 'globaltol')
    return g

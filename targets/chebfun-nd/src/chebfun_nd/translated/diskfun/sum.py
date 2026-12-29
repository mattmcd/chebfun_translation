"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if ml.ml_bool(ml.isempty(f)):
        f = ml.ml_empty()
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    D = _out_1
    rows = _out_2
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        r = chebfun('x')
        cols = ml.ml_times(r, cols)
        cols = ml.ml_dispatch('restrict', cols, ml.ml_horzcat(0, 1))
        f = ml.ml_mtimes(rows, ml.ml_transpose(ml.ml_mtimes(ml.sum(cols), D)))
        if ml.ml_bool(ml.isa(f, 'chebfun')):
            f = ml.ml_dispatch('simplify', f, ml.ml_empty(), 'globaltol')
        else:
            f = ml.ml_transpose(chebfun(f, ml.ml_get(dom, ml.ml_colon(1, 2))))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.ml_mtimes(cols, ml.ml_mtimes(D, ml.ml_transpose(ml.sum(rows))))
        if ml.ml_bool(ml.isa(f, 'chebfun')):
            f = ml.ml_dispatch('simplify', ml.ml_transpose(f), ml.ml_empty(), 'globaltol')
        else:
            f = chebfun(f, ml.ml_get(dom, ml.ml_colon(3, 4)))
    else:
        ml.error('CHEBFUN:DISKFUN:sum:unknown', "Undefined function 'sum' for that dimension")
    return f

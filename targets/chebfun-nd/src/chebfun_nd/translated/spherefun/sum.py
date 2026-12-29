"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/sum.m via matlab-backends (NumPy)."""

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
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigcoeffs', cols)
        a = _out_0
        ignore = _out_1
        k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.size(a, 1), 1)))
        intFactor = ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_get(k, ml.ml_colon(1, ml.ml_end(k, 0, 1), 2)), 2)))
        intCols = ml.sum(ml.bsxfun(ml.ml_times, ml.ml_get(a, ml.ml_colon(1, ml.ml_end(a, 0, 2), 2), ml.ML_COLON), intFactor))
        f = ml.ml_mtimes(rows, ml.ml_transpose(ml.ml_mtimes(intCols, D)))
        if ml.ml_bool(ml.isa(f, 'chebfun')):
            f = ml.ml_dispatch('simplify', ml.ml_transpose(f), ml.ml_empty(), 'globaltol')
        else:
            f = ml.ml_transpose(chebfun(f, ml.ml_get(dom, ml.ml_colon(1, 2))))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.ml_mtimes(cols, ml.ml_mtimes(D, ml.ml_transpose(ml.sum(rows))))
        if ml.ml_bool(ml.isa(f, 'chebfun')):
            f = ml.ml_dispatch('simplify', f, ml.ml_empty(), 'globaltol')
            f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(0, ml.pi))
        else:
            f = chebfun(f, ml.ml_horzcat(0, ml.pi))
    else:
        ml.error('CHEBFUN:SPHEREFUN:sum:unknown', "Undefined function 'sum' for that dimension")
    return f

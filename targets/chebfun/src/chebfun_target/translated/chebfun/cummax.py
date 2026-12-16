"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cummax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cummax(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return g
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    rows = _out_0
    cols = _out_1
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(rows, ml.Inf)) and ml.ml_bool(ml.ml_gt(cols, 1)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(cols, ml.Inf)) and ml.ml_bool(ml.ml_gt(rows, 1)))))):
        ml.error('CHEBFUN:CHEBFUN:cummax:quasi', 'CUMMAX does not currently support quasimatrices.')
    rowChebfun = 0
    if ml.ml_bool(ml.ml_eq(rows, 1)):
        rowChebfun = 1
        f = ml.ml_ctranspose(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f, 'local')
    fx = _out_0
    x = _out_1
    xCum = ml.ml_get(x, 1)
    fxCum = ml.ml_get(fx, 1)
    for i in ml.ml_iter(ml.ml_colon(2, ml.length(fx))):
        if ml.ml_bool(ml.ml_gt(ml.ml_get(fx, i), ml.ml_get(fxCum, ml.ml_end(fxCum, 0, 1)))):
            fxCum = ml.ml_horzcat(fxCum, ml.ml_get(fx, i))
            xCum = ml.ml_horzcat(xCum, ml.ml_get(x, i))
    x = xCum
    fx = fxCum
    if ml.ml_bool(ml.ml_gt(ml.ml_get(x, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))):
        fi = ml.ml_dispatch('simplify', ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(x, 1))))
        funs = ml.ml_getfield(fi, 'funs')
    else:
        funs = ml.ml_cell()
    for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(x), 1))):
        fi = ml.max(ml.ml_dispatch('simplify', ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(x, i), ml.ml_get(x, ml.ml_add(i, 1))))), ml.ml_get(fx, i))
        funs = ml.ml_horzcat(funs, ml.ml_getfield(fi, 'funs'))
    if ml.ml_bool(ml.ml_lt(ml.ml_get(x, ml.ml_end(x, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))):
        fi = chebfun(ml.ml_get(fx, ml.ml_end(fx, 0, 1)), ml.ml_horzcat(ml.ml_get(x, ml.ml_end(x, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
        funs = ml.ml_horzcat(funs, ml.ml_getfield(fi, 'funs'))
    g = chebfun(funs)
    if ml.ml_bool(rowChebfun):
        g = ml.ml_ctranspose(g)
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/recoverCoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def recoverCoeffs(L: Any = _UNSET) -> Any:
    p = ml.ml_empty()
    if ml.ml_bool(ml.isa(L, 'chebop')):
        L2 = linop(L)
    else:
        L2 = L
    s = ml.size(L2)
    m = ml.ml_getfield(L2, 'diffOrder')
    x = chebfun('x', ml.ml_getfield(L2, 'domain'), 2)
    x0 = chebfun(0, ml.ml_getfield(L2, 'domain'))
    p = ml.cell(s)
    p0 = ml.ml_mtimes(L, ml.repmat(x0, 1, ml.ml_get(s, 2)))
    for hh in ml.ml_iter(ml.ml_colon(1, ml.ml_get(s, 2))):
        x0l = ml.repmat(x0, 1, ml.ml_sub(hh, 1))
        x0r = ml.repmat(x0, 1, ml.ml_sub(ml.ml_get(s, 2), hh))
        p1 = ml.ml_mtimes(L, ml.ml_horzcat(x0l, ml.ml_add(1, ml.ml_mtimes(0, x)), x0r))
        p1 = ml.ml_sub(p1, p0)
        for ll in ml.ml_iter(ml.ml_colon(1, ml.ml_get(s, 1))):
            p = ml.ml_cell_set(p, ml.ml_cell_get(p1, ll), ll, hh)
        xk = x
        for kk in ml.ml_iter(ml.ml_colon(1, ml.max(ml.ml_get(m, ml.ML_COLON, hh)))):
            tmp = ml.ml_sub(ml.ml_mtimes(L, ml.ml_horzcat(x0l, ml.ml_get(xk, ml.ML_COLON, kk), x0r)), p0)
            for ll in ml.ml_iter(ml.ml_colon(1, ml.ml_get(s, 1))):
                if ml.ml_bool(ml.ml_gt(kk, ml.ml_get(m, ll, hh))):
                    continue
                _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(p, ll, hh), ml.ml_cell_get(tmp, ll), ml.ML_COLON, ml.ml_add(kk, 1))
                p = ml.ml_cell_set(p, _nested_tmp, ll, hh)
                for jj in ml.ml_iter(ml.ml_colon(1, kk)):
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(p, ll, hh), ml.ml_sub(ml.ml_get(ml.ml_cell_get(p, ll, hh), ml.ML_COLON, ml.ml_add(kk, 1)), ml.ml_times(ml.ml_get(ml.ml_cell_get(p, ll, hh), ml.ML_COLON, ml.ml_sub(ml.ml_add(kk, 1), jj)), ml.ml_get(xk, ml.ML_COLON, jj))), ml.ML_COLON, ml.ml_add(kk, 1))
                    p = ml.ml_cell_set(p, _nested_tmp, ll, hh)
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(p, ll, hh), ml.ml_dispatch('simplify', ml.ml_get(ml.ml_cell_get(p, ll, hh), ml.ML_COLON, ml.ml_add(kk, 1))), ml.ML_COLON, ml.ml_add(kk, 1))
                    p = ml.ml_cell_set(p, _nested_tmp, ll, hh)
            xk = ml.ml_horzcat(xk, ml.ml_mrdivide(ml.ml_times(x, ml.ml_get(xk, ml.ML_COLON, ml.ml_end(xk, 1, 2))), ml.ml_add(kk, 1)))
    return p

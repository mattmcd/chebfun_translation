"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = ml.ml_cell((ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(x), ml.exp(y))), '@(x,y)cos(x).*exp(y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(x, ml.ml_power(y, 2)))), '@(x,y)x.^2+x.*y.^2')))
    fx = ml.ml_cell((ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y)1+0*x'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_neg(ml.sin(x)), ml.exp(y))), '@(x,y)-sin(x).*exp(y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_neg(y), ml.sin(ml.ml_times(x, y)))), '@(x,y)-y.*sin(x.*y)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mtimes(2, x), ml.ml_power(y, 2))), '@(x,y)2*x+y.^2')))
    fy = ml.ml_cell((ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(x), ml.exp(y))), '@(x,y)cos(x).*exp(y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_neg(x), ml.sin(ml.ml_times(x, y)))), '@(x,y)-x.*sin(x.*y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(2, x), y)), '@(x,y)2*x.*y')))
    D = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(3), 1, ml.ml_neg(1), 2))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(f))):
        for r in ml.ml_iter(ml.ml_colon(1, ml.size(D, 1))):
            g = chebfun2(ml.ml_cell_get(f, jj), ml.ml_get(D, r, ml.ML_COLON))
            gx = chebfun2(ml.ml_cell_get(fx, jj), ml.ml_get(D, r, ml.ML_COLON))
            gy = chebfun2(ml.ml_cell_get(fy, jj), ml.ml_get(D, r, ml.ML_COLON))
            dx = ml.diff(g, 1, 2)
            dy = ml.diff(g, 1, 1)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dx, gx)), tol), j)
            j = ml.ml_add(j, 1)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dy, gy)), tol), j)
            j = ml.ml_add(j, 1)
    jj = 3
    g = chebfun2(ml.ml_cell_get(f, jj), ml.ml_get(D, r, ml.ML_COLON))
    err = ml.norm(ml.ml_sub(ml.diff(g), ml.diff(g, 1, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(g, 1), ml.diff(g, 1, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(g, 2), ml.diff(g, 2, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, ml.ml_mtimes(100, tol)), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(g, 2, 2), ml.diff(ml.diff(g, 1, 2), 1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    return pass_

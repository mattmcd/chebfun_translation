"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subsref(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)+diff(u,2,2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.size(ml.ml_get(N, 10, 10), 1), 100), 0), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.size(ml.ml_get(N, 10, 10), 2), 100), 0), 2)
    m = 5
    n = 10
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.size(ml.ml_get(N, m, n), 1), ml.ml_mtimes(m, n)), 0), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.size(ml.ml_get(N, m, n), 2), ml.ml_mtimes(m, n)), 0), 4)
    m = 5
    n = 10
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.size(ml.ml_get(N, m), 1), ml.ml_mpower(m, 2)), 0), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(N, n, n), ml.ml_get(N, n))), 0), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(N, 'coeffs'), ml.ml_vertcat(ml.ml_horzcat(0, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, 0)))), 0), 7)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.real(ml.exp(ml.ml_add(x, ml.ml_mtimes(1j, y))))), '@(x,y)real(exp(x+1i*y))'))
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(f, ml.ml_neg(1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(f, 1, ml.ML_COLON))
    N = ml.ml_setfield(N, 'ubc', ml.ml_get(f, ml.ML_COLON, 1))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(f, ml.ML_COLON, ml.ml_neg(1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(N, f)), 1e-11), 8)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_dispatch('laplacian', u)), '@(x,y,u)laplacian(u)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(f, ml.ml_neg(1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(f, 1, ml.ML_COLON))
    N = ml.ml_setfield(N, 'ubc', ml.ml_get(f, ml.ML_COLON, 1))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(f, ml.ML_COLON, ml.ml_neg(1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_mtimes(N, f)), 1e-11), 9)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_sphharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sphharm() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun.sphharm(2, 1)
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(ml.sqrt(ml.ml_mrdivide(ml.ml_mrdivide(15, 4), ml.pi))), x), z)), '@(x,y,z)-sqrt(15/4/pi)*x.*z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), 1)
    f = spherefun.sphharm(2, ml.ml_neg(1))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(ml.sqrt(ml.ml_mrdivide(ml.ml_mrdivide(15, 4), ml.pi))), y), z)), '@(x,y,z)-sqrt(15/4/pi)*y.*z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), 2)
    f = spherefun.sphharm(3, 1)
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, 4), ml.sqrt(ml.ml_mrdivide(ml.ml_mrdivide(21, 2), ml.pi))), x), ml.ml_sub(1, ml.ml_mtimes(5, ml.ml_power(z, 2))))), '@(x,y,z)1/4*sqrt(21/2/pi)*x.*(1-5*z.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_power(spherefun.sphharm(11, 9), 2)), 1)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_power(spherefun.sphharm(20, ml.ml_neg(8)), 2)), 1)), tol), 5)
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    jj = 6
    for m in ml.ml_iter(ml.ml_colon(1, 10)):
        for ll in ml.ml_iter(ml.ml_colon(m, ml.ml_add(m, 3))):
            u = spherefun.sphharm(ll, m)
            v = ml.ml_dispatch('laplacian', u)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_add(v, ml.ml_mtimes(ml.ml_mtimes(ll, ml.ml_add(ll, 1)), u)), ml.inf), tol), jj)
            jj = ml.ml_add(jj, 1)
    return pass_

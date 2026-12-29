"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_gaussfilt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_gaussfilt() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_add(1, ml.ml_mtimes(0, lam))), '@(lam,th)1+0*lam'))
    g = ml.ml_dispatch('gaussfilt', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 1)
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_add(1, ml.ml_mtimes(0, lam))), '@(lam,th)1+0*lam'))
    g = ml.ml_dispatch('gaussfilt', f, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 2)
    f = spherefun.sphharm(13, 7)
    sig = ml.ml_horzcat(1, 10, 100)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(sig))):
        g = ml.ml_dispatch('gaussfilt', f, 100)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g), ml.norm(f)), ml.ml_add(2, j))
        f = g
    f = ml.ml_add(2, spherefun.sphharm(12, 5))
    g = ml.ml_dispatch('gaussfilt', f, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', g), 2)), tol), ml.ml_add(j, 1))
    return pass_

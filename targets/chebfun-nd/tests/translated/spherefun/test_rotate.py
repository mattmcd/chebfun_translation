"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_rotate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
randnfunsphere = LazySymbol('chebfun_nd.translated.randnfunsphere', 'randnfunsphere')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rotate(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    angls = ml.ml_horzcat(0.1, 0.1, 0.1)
    f = randnfunsphere(0.05)
    g = ml.ml_dispatch('rotate', f, ml.ml_get(angls, 1), ml.ml_get(angls, 2), ml.ml_get(angls, 3))
    h = ml.ml_dispatch('rotate', g, ml.ml_neg(ml.ml_get(angls, 3)), ml.ml_neg(ml.ml_get(angls, 2)), ml.ml_neg(ml.ml_get(angls, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, h)), ml.ml_mtimes(10, tol)), 1)
    angls = ml.ml_horzcat(0.704147450733711, 1.158707918472494, 0.884902035498222)
    g = ml.ml_dispatch('rotate', f, ml.ml_get(angls, 1), ml.ml_get(angls, 2), ml.ml_get(angls, 3))
    h = ml.ml_dispatch('rotate', g, ml.ml_neg(ml.ml_get(angls, 3)), ml.ml_neg(ml.ml_get(angls, 2)), ml.ml_neg(ml.ml_get(angls, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, h)), ml.ml_mtimes(10, tol)), 2)
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_power(ml.sin(ml.ml_add(ml.ml_add(ml.cos(th), ml.ml_times(ml.cos(ml.ml_sub(lam, 0.2)), ml.sin(th))), ml.ml_times(ml.sin(ml.ml_add(lam, 0.4)), ml.sin(th)))), 8)), '@(lam,th)sin(cos(th)+cos(lam-0.2).*sin(th)+sin(lam+0.4).*sin(th)).^8'))
    g = ml.ml_dispatch('rotate', f, ml.ml_get(angls, 1), ml.ml_get(angls, 2), ml.ml_get(angls, 3), 'feval')
    h = ml.ml_dispatch('rotate', f, ml.ml_get(angls, 1), ml.ml_get(angls, 2), ml.ml_get(angls, 3), 'nufft')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), ml.ml_mtimes(10, tol)), 3)
    g = ml.ml_dispatch('rotate', f, ml.ml_get(angls, 1), ml.ml_get(angls, 2), ml.ml_get(angls, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', g), ml.ml_dispatch('sum2', f))), tol), 4)
    f = spherefun.sphharm(21, 0)
    g = ml.ml_dispatch('rotate', f, ml.sqrt(2), 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 5)
    f = spherefun.sphharm(10, 10)
    g = ml.ml_dispatch('rotate', f, ml.ml_mrdivide(ml.pi, 5), 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 6)
    f = ml.ml_add(spherefun.sphharm(4, 0), ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(5, 7)), spherefun.sphharm(4, 4)))
    g = ml.ml_dispatch('rotate', f, ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.pi, 2), 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 7)
    g = ml.ml_dispatch('rotate', g, ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.pi, 2), 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 8)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_coeffs2diskfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2diskfun() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun.coeffs2diskfun(0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', f), 1)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_power(r, 2)), '@(t,r)r.^2'), 'polar')
    g = diskfun.coeffs2diskfun(ml.ml_dispatch('coeffs2', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 2)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    g = diskfun.coeffs2diskfun(ml.ml_dispatch('coeffs2', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 3)
    f = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(0.5, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(0.5, ml.sqrt(2))), 2))))), '@(x,y)exp(-10*((x-0.5/sqrt(2)).^2+(y-0.5/sqrt(2)).^2))'))
    g = diskfun.coeffs2diskfun(ml.ml_dispatch('coeffs2', f))
    pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(f, g)), 4)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    c = ml.ml_mtimes(ml.ml_mrdivide(1j, 2), ml.ml_vertcat(ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, ml.ml_neg(1))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, diskfun.coeffs2diskfun(c))), tol), 5)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_times(ml.ml_power(r, 3), ml.cos(ml.ml_mtimes(3, t))), ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(t), 2)))), '@(t,r)r.^3.*cos(3*t)+r.^2.*(sin(t)).^2'), 'polar')
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 8), ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_neg(1), 0, 2, 0, ml.ml_neg(1), 0), ml.ml_horzcat(3, 0, 0, 0, 0, 0, 3), ml.ml_horzcat(0, ml.ml_neg(1), 0, 2, 0, ml.ml_neg(1), 0), ml.ml_horzcat(1, 0, 0, 0, 0, 0, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, diskfun.coeffs2diskfun(c))), tol), 6)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_coeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_power(r, 2)), '@(t,r)r.^2'), 'polar')
    c = ml.ml_ctranspose(ml.ml_horzcat(0.5, 0, 0.5))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 1)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    c = ml.ml_mtimes(ml.ml_mrdivide(1j, 2), ml.ml_vertcat(ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, ml.ml_neg(1))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 2)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_power(r, 2), ml.ml_times(r, ml.ml_add(ml.ml_mtimes(4, ml.cos(t)), ml.ml_mtimes(2, ml.sin(t)))))), '@(t,r)r.^2+r.*(4*cos(t)+2*sin(t))'), 'polar')
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 2), ml.ml_vertcat(ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(ml.ml_add(4, ml.ml_mtimes(2, 1j)), 0, ml.ml_sub(4, ml.ml_mtimes(2, 1j))), ml.ml_horzcat(0, 1, 0)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 3)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_times(ml.ml_power(r, 3), ml.cos(ml.ml_mtimes(3, t))), ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(t), 2)))), '@(t,r)r.^3.*cos(3*t)+r.^2.*(sin(t)).^2'), 'polar')
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 8), ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_neg(1), 0, 2, 0, ml.ml_neg(1), 0), ml.ml_horzcat(3, 0, 0, 0, 0, 0, 3), ml.ml_horzcat(0, ml.ml_neg(1), 0, 2, 0, ml.ml_neg(1), 0), ml.ml_horzcat(1, 0, 0, 0, 0, 0, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 4)
    f = diskfun(ml.zeros(5, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), ml.zeros(5, 4))), 0), 5)
    return pass_

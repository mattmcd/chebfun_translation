"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_grad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_grad() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = diskfun()
    f = ml.ml_dispatch('grad', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfunv')), 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('grad', f)), tol), 2)
    u = ml.ml_dispatch('grad', diskfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_power(x, 4), ml.ml_sub(y, ml.ml_power(y, 2)))), '@(x,y,z)x.^4.*(y-y.^2)')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(4, ml.ml_power(x, 3)), ml.ml_sub(y, ml.ml_power(y, 2)))), '@(x,y)4*x.^3.*(y-y.^2)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_power(x, 4), ml.ml_sub(1, ml.ml_mtimes(2, y)))), '@(x,y)x.^4.*(1-2*y)'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    u = ml.ml_dispatch('grad', diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(4, x)), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(4*x).*sin(x.*y)')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), ml.sin(ml.ml_mtimes(4, x))), ml.sin(ml.ml_times(x, y))), ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(4, x)), ml.cos(ml.ml_times(x, y))), y))), '@(x,y)-4*sin(4*x).*sin(x.*y)+cos(4*x).*cos(x.*y).*y'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(4, x)), ml.cos(ml.ml_times(x, y))), x)), '@(x,y)cos(4*x).*cos(x.*y).*x'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(2, tol)), 4)
    u = ml.ml_dispatch('grad', diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(3), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(ml.ml_add(y, 0.2), 2))))), '@(x,y)exp(-3*(x.^2+(y+.2).^2))')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_neg(6), x), ml.exp(ml.ml_mtimes(ml.ml_neg(3), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(ml.ml_add(y, 0.2), 2)))))), '@(x,y)-6.*x.*exp(-3*(x.^2+(y+.2).^2))'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_neg(6), ml.ml_add(y, 0.2)), ml.exp(ml.ml_mtimes(ml.ml_neg(3), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(ml.ml_add(y, 0.2), 2)))))), '@(x,y)-6.*(y+.2).*exp(-3*(x.^2+(y+.2).^2))'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 5)
    gradientu = ml.ml_dispatch('gradient', diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(3), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(ml.ml_add(y, 0.2), 2))))), '@(x,y)exp(-3*(x.^2+(y+.2).^2))')))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(u, gradientu), 6)
    return pass_

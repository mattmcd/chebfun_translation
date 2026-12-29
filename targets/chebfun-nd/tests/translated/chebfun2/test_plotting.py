"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(ml.ml_mtimes(10, x), y)))), '@(x,y)exp(cos(10*x.*y))'))
    # command: hold off
    ml.plot(f)
    j = ml.ishold()
    ml.surf(f)
    j = ml.ml_add(j, ml.ishold())
    ml.contour(f)
    j = ml.ml_add(j, ml.ishold())
    ml.ml_dispatch('waterfall', f)
    j = ml.ml_add(j, ml.ishold())
    ml.surf(f)
    j = ml.ml_add(j, ml.ishold())
    # command: close all
    if ml.ml_bool(ml.ml_eq(j, 0)):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(1), 2))
    ml.plot(f)
    ml.surf(f)
    ml.contour(f)
    ml.ml_dispatch('waterfall', f)
    # command: close all
    pass_ = ml.ml_set_cow(pass_, 1, 2)
    h = ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_mtimes(0.75, ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_add(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 2), 2), ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 2), 2))), 4))), ml.ml_mtimes(0.75, ml.exp(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(ml.ml_add(ml.ml_mtimes(9, x), 1), 2)), 49), ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(9, y), 1), 10))))), ml.ml_mtimes(0.5, ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_add(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 7), 2), ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 3), 2))), 4)))), ml.ml_mtimes(0.2, ml.exp(ml.ml_sub(ml.ml_neg(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 4), 2)), ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 7), 2)))))), '@(x,y).75*exp(-((9*x-2).^2+(9*y-2).^2)/4)+.75*exp(-((9*x+1).^2)/49-(9*y+1)/10)+.5*exp(-((9*x-7).^2+(9*y-3).^2)/4)-.2*exp(-(9*x-4).^2-(9*y-7).^2)')
    H = chebfun2(h)
    ml.ml_dispatch('waterfall', H, '-')
    # command: close all
    pass_ = ml.ml_set_cow(pass_, 1, 3)
    return pass_

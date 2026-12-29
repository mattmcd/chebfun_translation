"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_times(ml.ml_power(r, 3), ml.sin(ml.ml_mtimes(3, t))), ml.cos(ml.ml_mtimes(4, ml.ml_power(r, 2))))), '@(t,r)r.^3.*sin(3*t)+cos(4*r.^2)'), 'polar')
    # command: hold off
    ml.plot(f)
    j = ml.ishold()
    ml.surf(f)
    j = ml.ml_add(j, ml.ishold())
    ml.contour(f)
    j = ml.ml_add(j, ml.ishold())
    # command: close all
    if ml.ml_bool(ml.ml_eq(j, 0)):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    ml.plot(f)
    ax = axis
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_sub(ax, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)), 0)), 2)
    # command: close all
    ml.contour(f)
    ax = axis
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_sub(ax, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)), 0)), 3)
    # command: close all
    ml.plot(f, '.-')
    pass_ = ml.ml_set_cow(pass_, 1, 4)
    # command: close all
    ml.contour(f, ml.ml_horzcat(0, 0), 'k-')
    pass_ = ml.ml_set_cow(pass_, 1, 5)
    # command: close all
    return pass_

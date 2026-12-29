"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    r = ml.roots(f)
    if ml.ml_bool(ml.ml_not(ml.isempty(r))):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(2, ml.ml_power(x, 2))), '@(x,y)2+x.^2'))
    r = ml.roots(f)
    if ml.ml_bool(ml.isempty(r)):
        pass_ = ml.ml_set_cow(pass_, 1, 2)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_sub(ml.ml_power(r, 2), ml.ml_mpower(0.5, 2))), '@(t,r)r.^2-.5^2'), 'polar')
    r = ml.roots(f)
    x = chebpts(257)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(0.5, ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, x), ml.pi))), ml.ml_get(r, x))), tol), 3)
    f = diskfun(ml.ml_anon((lambda t, r: ml.cos(ml.ml_mtimes(5, r))), '@(t,r)cos(5*r)'), 'polar')
    r = ml.roots(f)
    rt = ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 5), ml.ml_horzcat(1, 2)), ml.ml_mrdivide(ml.pi, 10))
    rt = ml.ml_times(rt, ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, x), ml.pi)))
    r1 = ml.ml_get(r, ml.ML_COLON, 1)
    r2 = ml.ml_get(r, ml.ML_COLON, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(rt, ml.ML_COLON, 1), ml.ml_get(r1, x))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(rt, ml.ML_COLON, 2), ml.ml_get(r2, x))), tol), 5)
    x = diskfun(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = diskfun(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    f = ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_mrdivide(1, 4))
    r = ml.roots(f, x)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_neg(0.5)), ml.ml_horzcat(0, 0.5)))), tol), 6)
    return pass_

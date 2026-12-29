"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots01.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots01(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_mtimes(144, ml.ml_add(ml.ml_power(x, 4), ml.ml_power(y, 4))), ml.ml_mtimes(225, ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)))), ml.ml_times(ml.ml_mtimes(350, ml.ml_power(x, 2)), ml.ml_power(y, 2))), 81)), '@(x,y)144*(x.^4+y.^4)-225*(x.^2+y.^2)+350*x.^2.*y.^2+81'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(y, ml.ml_power(x, 6))), '@(x,y)y-x.^6'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(ml.ml_power(y, 2), ml.ml_power(x, 3)), ml.ml_sub(ml.ml_power(ml.ml_sub(y, 0.7), 2), ml.ml_power(ml.ml_sub(x, 0.3), 3))), ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.2), 2), ml.ml_power(ml.ml_add(x, 0.8), 3))), ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.2), 2), ml.ml_power(ml.ml_sub(x, 0.8), 3)))), '@(x,y)(y.^2-x.^3).*((y-0.7).^2-(x-0.3).^3).*((y+0.2).^2-(x+0.8).^3).*((y+0.2).^2-(x-0.8).^3)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.4), 3), ml.ml_power(ml.ml_sub(x, 0.4), 2)), ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.3), 3), ml.ml_power(ml.ml_sub(x, 0.3), 2))), ml.ml_sub(ml.ml_power(ml.ml_sub(y, 0.5), 3), ml.ml_power(ml.ml_add(x, 0.6), 2))), ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.3), 3), ml.ml_power(ml.ml_sub(ml.ml_mtimes(2, x), 0.8), 3)))), '@(x,y)((y+.4).^3-(x-.4).^2).*((y+.3).^3-(x-.3).^2).*((y-.5).^3-(x+.6).^2).*((y+0.3).^3-(2*x-0.8).^3)'))
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_sub(ml.length(r2), 13)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1e3, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1e3, tol)), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_power(y, 2), ml.ml_power(x, 3))), '@(x,y)y.^2-x.^3'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_power(ml.ml_add(y, 0.1), 3), ml.ml_power(ml.ml_sub(x, 0.1), 2))), '@(x,y)(y+.1).^3-(x-.1).^2'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    p = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_sub(x, y), 0.5)), '@(x,y)x-y+.5'))
    q = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    r = ml.roots(ml.ml_vertcat(p, q))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_horzcat(ml.ml_neg(0.25), 0.25))), tol), j)
    j = ml.ml_add(j, 1)
    p = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(y, ml.ml_mrdivide(x, 2)), ml.ml_mrdivide(1, 10))), '@(x,y)y+x/2+1/10'))
    q = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_sub(y, ml.ml_mtimes(2.1, x)), 2)), '@(x,y)y-2.1*x+2'))
    r = ml.roots(ml.ml_vertcat(p, q), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_horzcat(0.730769230769231, ml.ml_neg(0.465384615384615)))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_

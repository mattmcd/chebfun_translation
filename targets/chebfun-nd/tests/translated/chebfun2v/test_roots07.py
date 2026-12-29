"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots07.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots07(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 1), ml.ml_sub(x, 1.1))), '@(x,y)(x.^2+y.^2-1).*(x-1.1)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(ml.ml_times(ml.ml_mtimes(25, x), y), 12), ml.ml_sub(x, 1.1))), '@(x,y)(25*x.*y-12).*(x-1.1)'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_power(y, 4), ml.ml_mtimes(ml.ml_neg(1), ml.ml_power(y, 3))), ml.ml_times(ml.ml_mtimes(2, ml.ml_power(x, 2)), ml.ml_power(y, 2))), ml.ml_times(ml.ml_mtimes(3, ml.ml_power(x, 2)), y)), ml.ml_power(x, 4))), '@(x,y)y.^4+(-1)*y.^3+(2*x.^2).*(y.^2)+(3*x.^2).*y+(x.^4)'))
    g = ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(y, 10), ml.ml_times(ml.ml_mtimes(2, ml.ml_power(x, 8)), ml.ml_power(y, 2))), ml.ml_times(ml.ml_mtimes(4, ml.ml_power(x, 4)), y)), 2)), '@(x,y)y.^10-2*(x.^8).*(y.^2)+4*(x.^4).*y-2')
    g = chebfun2((lambda g=g: ml.ml_anon((lambda x, y: ml.ml_get(g, ml.ml_mtimes(2, x), ml.ml_mtimes(2, ml.ml_add(y, 0.5)))), '@(x,y)g(2*x,2*(y+.5))'))())
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1000, tol)), j)
    j = ml.ml_add(j, 1)
    a = 1e-9
    rect = ml.ml_mtimes(a, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    f = chebfun2((lambda a=a: ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_mrdivide(ml.ml_times(x, y), ml.ml_mpower(a, 2))), ml.sin(ml.ml_mrdivide(ml.ml_times(ml.ml_mtimes(3, x), y), ml.ml_mpower(a, 2))))), '@(x,y)cos(x.*y/a^2)+sin(3*x.*y/a^2)'))(), rect)
    g = chebfun2((lambda a=a: ml.ml_anon((lambda x, y: ml.ml_sub(ml.cos(ml.ml_mrdivide(y, a)), ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_mtimes(2, x), y), ml.ml_mpower(a, 2))))), '@(x,y)cos(y/a)-cos(2*x.*y/a^2)'))(), rect)
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1000, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1000, tol)), j)
    j = ml.ml_add(j, 1)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    _out_0, _out_1, _out_2 = ml.ml_getfield(cheb, 'xyz')
    x = _out_0
    y = _out_1
    z = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), 1)))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 1), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), 1)))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 2), ml.ml_times(x, ml.ml_add(y, 1)))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 3), ml.ml_times(x, ml.ml_add(z, 1)))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y), ml.ml_times(y, ml.ml_add(x, 1)))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 1), ml.ml_times(y, ml.ml_add(x, 1)))), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 2), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(y, 2), 1)))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 3), ml.ml_times(y, ml.ml_add(z, 1)))), tol), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z), ml.ml_times(z, ml.ml_add(x, 1)))), tol), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 1), ml.ml_times(z, ml.ml_add(x, 1)))), tol), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 2), ml.ml_times(z, ml.ml_add(y, 1)))), tol), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 3), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(z, 2), 1)))), tol), 12)
    x = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(ml.ml_neg(1.1), 2, ml.ml_neg(0.2), 3, 5, 6))
    y = chebfun3(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_horzcat(ml.ml_neg(1.1), 2, ml.ml_neg(0.2), 3, 5, 6))
    z = chebfun3(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(ml.ml_neg(1.1), 2, ml.ml_neg(0.2), 3, 5, 6))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), ml.ml_mpower(ml.ml_neg(1.1), 2))))), tol), 13)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 1), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), ml.ml_mpower(ml.ml_neg(1.1), 2))))), tol), 14)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 2), ml.ml_times(x, ml.ml_add(y, 0.2)))), tol), 15)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 3), ml.ml_times(x, ml.ml_sub(z, 5)))), tol), 16)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y), ml.ml_times(y, ml.ml_add(x, 1.1)))), tol), 17)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 1), ml.ml_times(y, ml.ml_add(x, 1.1)))), tol), 18)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 2), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(y, 2), ml.ml_mpower(ml.ml_neg(0.2), 2))))), tol), 19)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 3), ml.ml_times(y, ml.ml_sub(z, 5)))), tol), 20)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z), ml.ml_times(z, ml.ml_add(x, 1.1)))), tol), 21)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 1), ml.ml_times(z, ml.ml_add(x, 1.1)))), tol), 22)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 2), ml.ml_times(z, ml.ml_add(y, 0.2)))), tol), 23)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(z, 3), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(z, 2), ml.ml_mpower(5, 2))))), tol), 24)
    f = ml.sin(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.1)), ml.ml_add(z, 0.1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(ml.cumsum(ml.cumsum(f), 2), 3), ml.ml_dispatch('cumsum3', f))), tol), 25)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(ml.cumsum(ml.cumsum(f, 1), 2), 3), ml.ml_dispatch('cumsum3', f))), tol), 26)
    f = chebfun(ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    f3 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(x)), '@(x,y,z)exp(x)'))
    g = ml.cumsum(f)
    g3 = ml.cumsum(f3)
    g3x = ml.ml_get(g3, ml.ML_COLON, 0, 0.3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g3x, g)), tol), 27)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x), ml.ml_times(x, ml.ml_add(y, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 2), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 2), ml.ml_times(y, ml.ml_add(x, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(y, 2), 1)))), tol), j)
    j = ml.ml_add(j, 1)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(1.1), 2, ml.ml_neg(0.2), 3))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(ml.ml_neg(1.1), 2, ml.ml_neg(0.2), 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x), ml.ml_times(x, ml.ml_add(y, 0.2)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(x, 2), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(x, 2), ml.ml_mpower(1.1, 2))))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y, 2), ml.ml_times(y, ml.ml_add(x, 1.1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(y), ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_power(y, 2), ml.ml_mpower(0.2, 2))))), tol), j)
    j = ml.ml_add(j, 1)
    f = ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(ml.cumsum(f), 2), ml.ml_dispatch('cumsum2', f))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(ml.cumsum(f, 2)), ml.ml_dispatch('cumsum2', f))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_

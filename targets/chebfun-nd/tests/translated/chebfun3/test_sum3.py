"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_sum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_dispatch('sum3', chebfun3())), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 8)), tol), 2)
    f = cheb.gallery3('runge')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 4.28685406230184188268)), tol), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(0, 1, 0, 2, 0, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 3)), tol), 4)
    f = chebfun3(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_horzcat(0, 1, 0, 2, 0, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 6)), tol), 5)
    f = chebfun3(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(0, 1, 0, 2, 0, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 9)), tol), 6)
    return pass_

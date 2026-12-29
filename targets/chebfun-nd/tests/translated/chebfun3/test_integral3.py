"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_integral3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_dispatch('integral3', chebfun3())), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(0, 2, 0, 3, ml.ml_neg(1), 4))
    I = ml.ml_dispatch('integral3', f, ml.ml_horzcat(0, 1, 0, 2, 0, 3))
    exact = 3
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, exact)), tol), 2)
    return pass_

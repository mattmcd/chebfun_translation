"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_cumsum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsum3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    _out_0, _out_1, _out_2 = ml.ml_getfield(cheb, 'xyz')
    x = _out_0
    y = _out_1
    z = _out_2
    f = x
    g = ml.ml_dispatch('cumsum3', f)
    gExact = ml.ml_times(ml.ml_times(ml.ml_add(y, 1), ml.ml_add(z, 1)), ml.ml_sub(ml.ml_mrdivide(ml.ml_power(x, 2), 2), ml.ml_mrdivide(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, gExact)), tol), 1)
    return pass_

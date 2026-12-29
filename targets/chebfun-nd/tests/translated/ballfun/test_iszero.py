"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = ballfun(ml.ones(21, 20, 22))
    g = ml.ml_sub(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', g), 1)
    f = ballfun(ml.ml_mpower(10, ml.ml_neg(20)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('iszero', f), 0), 2)
    f = ballfun(0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', f), 3)
    return pass_

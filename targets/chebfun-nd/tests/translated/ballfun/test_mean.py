"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps')
    f = ballfun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
    I = ml.mean(f, 1)
    g = spherefun(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 1)
    f = ballfun(ml.ml_anon((lambda x, y, z: 2), '@(x,y,z)2'))
    I = ml.mean(f, 2)
    g = diskfun(2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 2)
    f = ballfun(ml.ml_anon((lambda x, y, z: 3), '@(x,y,z)3'))
    I = ml.mean(f, 3)
    g = diskfun(3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 3)
    return pass_

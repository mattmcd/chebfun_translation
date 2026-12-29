"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_mean2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
    f = ballfun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
    I = ml.ml_dispatch('mean2', f, ml.ml_horzcat(1, 2))
    g = chebfun(ml.ml_anon((lambda x: 1), '@(x)1'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 1)
    f = ballfun(ml.ml_anon((lambda x, y, z: 2), '@(x,y,z)2'))
    I = ml.ml_dispatch('mean2', f, ml.ml_horzcat(2, 3))
    g = chebfun(ml.ml_anon((lambda x: 2), '@(x)2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 2)
    f = ballfun(ml.ml_anon((lambda x, y, z: 3), '@(x,y,z)3'))
    I = ml.ml_dispatch('mean2', f, ml.ml_horzcat(1, 3))
    g = chebfun(ml.ml_anon((lambda x: 3), '@(x)3'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, g)), tol), 3)
    return pass_

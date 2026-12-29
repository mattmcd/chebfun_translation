"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
    f = ballfun(ml.ones(21, 22, 22))
    F = ballfunv(f, f, f)
    g = ballfun(ml.ml_mtimes(2, ml.ones(21, 22, 22)))
    G = ballfunv(g, g, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(2, F), G)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(F, 2), G)), tol), 2)
    V = ballfunv(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(y)), '@(x,y,z)cos(y)'))
    exact = ballfunv(ml.ml_anon((lambda x, y, z: ml.ml_times(x, ml.cos(y))), '@(x,y,z)x.*cos(y)'), ml.ml_anon((lambda x, y, z: ml.ml_times(y, ml.cos(y))), '@(x,y,z)y.*cos(y)'), ml.ml_anon((lambda x, y, z: ml.ml_times(z, ml.cos(y))), '@(x,y,z)z.*cos(y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(V, f), exact)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, V), exact)), tol), 4)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_uminus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
    F1 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(y)), '@(x,y,z)cos(y)'))
    F2 = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(x)), '@(x,y,z)sin(x)'))
    F3 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
    F = ballfunv(F1, F2, F3)
    G = ml.ml_neg(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_add(F, G)), tol), 1)
    return pass_

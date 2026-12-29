"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = diskfunv(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    h = ml.compose(F, g)
    h_true = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 1)
    G = chebfun2v(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'), ml.ml_anon((lambda x, y: ml.ml_sub(x, y)), '@(x,y)x-y'))
    H = ml.compose(F, G)
    H_true = diskfunv(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'), ml.ml_anon((lambda x, y: ml.ml_sub(x, y)), '@(x,y)x-y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 2)
    return pass_

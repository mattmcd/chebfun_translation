"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_domainvolume.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_domainvolume(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)cos(x+y+z)')
    f = chebfun3(ff)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('domainvolume', f), 8), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1, ml.ml_neg(3), 0)
    f = chebfun3(ff, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('domainvolume', f), 27), 2)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi)
    f = chebfun3(ff, 'trig', dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('domainvolume', f), ml.ml_mpower(ml.ml_mtimes(2, ml.pi), 3))), tol), 3)
    return pass_

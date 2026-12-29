"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_isPeriodicTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isPeriodicTech(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', f)), 1)
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(ml.pi, x))), '@(x,y,z)cos(pi*x)'), 'trig')
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, y))), '@(x,y,z)sin(pi*y)'), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_vertcat(f1, f2)), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_vertcat(f1, f2, f2)), 3)
    F = ml.ml_vertcat(f1, f2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_vertcat(F, f2)), 4)
    return pass_

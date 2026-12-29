"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_isPeriodicTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isPeriodicTech(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', f)), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(ml.pi, x))), '@(x,y,z)cos(pi*x)'), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', f), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), '@(x,y,z)exp(1i*pi*x)'), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', f), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.cos(x), ml.sin(z))), '@(x,y,z)cos(x).*sin(z)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', f), 4)
    return pass_

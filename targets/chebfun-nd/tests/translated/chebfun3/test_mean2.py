"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_mean2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_power(x, 2), ml.ml_power(y, 4)), ml.exp(z))), '@(x,y,z)x.^2.*y.^4.*exp(z)'))
    g = chebfun(ml.ml_anon((lambda z: ml.ml_mrdivide(ml.exp(z), 15)), '@(z)exp(z)/15'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('mean2', f), g)), tol), 1)
    return pass_

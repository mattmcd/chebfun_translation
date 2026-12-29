"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_mean3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_power(x, 2), ml.ml_power(y, 4)), ml.exp(z))), '@(x,y,z)x.^2.*y.^4.*exp(z)'))
    exact = ml.ml_mrdivide(ml.ml_sub(ml.exp(1), ml.exp(ml.ml_neg(1))), 30)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean3', f), exact)), tol), 1)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, x)), 2), ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(y, z))), 2))), '@(x,y,z)sin(pi*x).^2+sin(pi*(y+z)).^2')
    f = chebfun3(ff)
    exact = 1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean3', f), exact)), tol), 2)
    return pass_

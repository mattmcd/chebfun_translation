"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_root.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_root(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(y, ml.ml_power(x, 2))), '@(x,y,z)y-x.^2'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(z, ml.ml_power(x, 3))), '@(x,y,z)z-x.^3'))
    h = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.exp(ml.ml_times(x, ml.sin(ml.ml_add(ml.ml_add(ml.ml_neg(2), y), z)))))), '@(x,y,z)cos(exp(x.*sin(-2+y+z)))'))
    F = ml.ml_vertcat(f, g, h)
    r = ml.ml_dispatch('root', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.numel(r), 3), 1)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_lt(ml.ml_get(F, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), ml.ml_vertcat(tol, tol, tol))), 2)
    return pass_

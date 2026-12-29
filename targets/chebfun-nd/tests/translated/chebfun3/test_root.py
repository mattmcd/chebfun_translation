"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_root.m via matlab-backends (NumPy)."""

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
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(y, ml.ml_power(x, 2))), '@(x,y,z)y-x.^2'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_sub(z, ml.ml_power(x, 3))), '@(x,y,z)z-x.^3'))
    h = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.exp(ml.ml_times(x, ml.sin(ml.ml_add(ml.ml_add(ml.ml_neg(2), y), z)))))), '@(x,y,z)cos(exp(x.*sin(-2+y+z)))'))
    r = ml.ml_dispatch('root', f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(f, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(g, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(h, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 3)
    tol = 1e-2
    f = chebfun3((lambda tol=tol: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_power(x, 2), tol)), '@(x,y,z)x.^2-tol'))())
    g = chebfun3((lambda tol=tol: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_power(y, 2), tol)), '@(x,y,z)y.^2-tol'))())
    h = chebfun3((lambda tol=tol: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_power(z, 2), tol)), '@(x,y,z)z.^2-tol'))())
    r = ml.ml_dispatch('root', f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(f, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(g, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(h, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), tol), 6)
    return pass_

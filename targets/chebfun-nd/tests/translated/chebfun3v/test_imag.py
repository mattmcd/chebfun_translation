"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_imag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'))
    g = ml.imag(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g), tol), 1)
    f = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'))
    g = ml.imag(ml.ml_mtimes(1j, f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), ml.ml_mtimes(100, tol)), 2)
    f1 = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'))
    f2 = chebfun3v(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, ml.ml_power(y, 2)), z))), '@(x,y,z)sin(x+y.^2+z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, ml.ml_power(y, 2)), z))), '@(x,y,z)sin(x+y.^2+z)'), ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'))
    g = ml.imag(ml.ml_add(f1, ml.ml_mtimes(1j, f2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f2, g)), ml.ml_mtimes(100, tol)), 3)
    return pass_

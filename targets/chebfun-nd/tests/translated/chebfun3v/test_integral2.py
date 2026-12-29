"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    S = chebfun2v(ml.ml_anon((lambda r, phi: ml.ml_times(r, ml.cos(phi))), '@(r,phi)r.*cos(phi)'), ml.ml_anon((lambda r, phi: ml.ml_times(r, ml.sin(phi))), '@(r,phi)r.*sin(phi)'), ml.ml_anon((lambda r, phi: ml.ml_mtimes(0, r)), '@(r,phi)0*r'), ml.ml_horzcat(0, 1, 0, ml.ml_mtimes(2, ml.pi)))
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, y)), '@(x,y,z)0*y'), ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_mtimes(0, x), 1)), '@(x,y,z)0*x+1'))
    I = ml.integral2(F, S)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, ml.pi)), tol), 1)
    return pass_

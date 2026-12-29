"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_gradient.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_gradient(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    exactGrad = chebfun3v(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    fGrad = ml.ml_dispatch('grad', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exactGrad, fGrad)), tol), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.sin(z))), '@(x,y,z)cos(x).*exp(y).*sin(z)'))
    exactGrad = chebfun3v(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(ml.sin(x)), ml.exp(y)), ml.sin(z))), '@(x,y,z)-sin(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.sin(z))), '@(x,y,z)cos(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.cos(z))), '@(x,y,z)cos(x).*exp(y).*cos(z)'))
    fGrad = ml.ml_dispatch('grad', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exactGrad, fGrad)), tol), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    exactGrad = chebfun3v(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(y), z), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-y.*z.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), z), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.*z.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), y), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.*y.*sin(x.*y.*z)'))
    fGrad = ml.ml_dispatch('grad', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exactGrad, fGrad)), tol), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(ml.ml_times(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)x.^2+x.*y.^2.*z.^3'))
    exactGrad = chebfun3v(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_mtimes(2, x), ml.ml_times(ml.ml_power(y, 2), ml.ml_power(z, 3)))), '@(x,y,z)2*x+y.^2.*z.^3'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(2, x), y), ml.ml_power(z, 3))), '@(x,y,z)2*x.*y.*z.^3'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(3, x), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)3*x.*y.^2.*z.^2'))
    fGrad = ml.ml_dispatch('grad', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exactGrad, fGrad)), tol), 4)
    return pass_

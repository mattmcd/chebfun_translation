"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3t/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_add(x, z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)cos(x+z)+sin(x.*y.*z)')
    fstr = 'cos(x+z) + sin(x.*y.*z)'
    f1 = chebfun3t(ff)
    f2 = chebfun3t(ff, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, ml.linspace(ml.ml_neg(1), 1))
    xx = _out_0
    yy = _out_1
    zz = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f1, xx, yy, zz), ml.ml_get(ff, xx, yy, zz)))))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f2, xx, yy, zz), ml.ml_get(ff, xx, yy, zz)))))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f1, xx, yy, zz), ml.ml_get(f2, xx, yy, zz)))))), tol), 3)
    f3 = chebfun3t(fstr)
    f4 = chebfun3t(fstr, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f1, xx, yy, zz), ml.ml_get(f3, xx, yy, zz)))))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f3, xx, yy, zz), ml.ml_get(f4, xx, yy, zz)))))), tol), 5)
    g = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(ml.cos(x), y), z), ml.ml_times(ml.ml_times(x, z), ml.sin(y)))), '@(x,y,z)cos(x).*y.*z+x.*z.*sin(y)')
    f = chebfun3t(g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0.1, ml.ml_mrdivide(ml.pi, 6), ml.ml_neg(0.3)), ml.feval(g, 0.1, ml.ml_mrdivide(ml.pi, 6), ml.ml_neg(0.3)))), tol), 6)
    f = ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_times(ml.ml_times(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))))), '@(x,y,z)1./(1+x.^2.*y.^2.*z.^2)')
    ffch = chebfun3t((lambda f=f: ml.ml_anon((lambda x, y, z: ml.ml_get(f, x, y, z)), '@(x,y,z)f(x,y,z)'))(), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(2), 2))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, ml.linspace(ml.ml_neg(2), 2))
    xx = _out_0
    yy = _out_1
    zz = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, xx, yy, zz), ml.ml_get(ffch, xx, yy, zz)))))), tol), 7)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(ml.ml_mtimes(80, x), y), z))), '@(x,y,z)sin(80*x+y+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.size(ml.ml_getfield(f, 'coeffs'), 2), 50), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.size(ml.ml_getfield(f, 'coeffs'), 3), 50), 9)
    f = chebfun(ml.ml_anon((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x)1./(1+25*x.^2)'))
    f2 = chebfun3t(ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x,y,z)1./(1+25*x.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.size(ml.ml_getfield(f2, 'coeffs'), 2), ml.ml_add(ml.length(f), 20)), 10)
    return pass_

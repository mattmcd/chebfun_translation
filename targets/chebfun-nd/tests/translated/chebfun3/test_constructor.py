"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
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
    f1 = chebfun3(ff)
    f2 = chebfun3(ff, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 1)
    f3 = chebfun3(fstr)
    f4 = chebfun3(fstr, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f3)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f4)), tol), 3)
    f5 = chebfun3((lambda f4=f4: ml.ml_anon((lambda x, y, z: ml.ml_get(f4, x, y, z)), '@(x,y,z)f4(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f5)), tol), 4)
    f5 = chebfun3((lambda f4=f4: ml.ml_anon((lambda x, y, z: ml.ml_get(f4, x, y, z)), '@(x,y,z)f4(x,y,z)'))(), 'fiberDim', 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f5)), tol), 5)
    f5 = chebfun3((lambda f4=f4: ml.ml_anon((lambda x, y, z: ml.ml_get(f4, x, y, z)), '@(x,y,z)f4(x,y,z)'))(), 'fiberDim', 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f5)), tol), 6)
    f5 = chebfun3((lambda f4=f4: ml.ml_anon((lambda x, y, z: ml.ml_get(f4, x, y, z)), '@(x,y,z)f4(x,y,z)'))(), 'fiberDim', 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f5)), tol), 7)
    g = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(ml.cos(x), y), z), ml.ml_times(ml.ml_times(x, z), ml.sin(y)))), '@(x,y,z)cos(x).*y.*z+x.*z.*sin(y)')
    f = chebfun3(g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0.1, ml.ml_mrdivide(ml.pi, 6), ml.ml_neg(0.3)), ml.feval(g, 0.1, ml.ml_mrdivide(ml.pi, 6), ml.ml_neg(0.3)))), tol), 8)
    g = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(x, y), z), ml.ml_times(ml.ml_power(y, 2), z))), '@(x,y,z)x.*y.*z+y.^2.*z')
    f = chebfun3(g)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    r1 = _out_0
    r2 = _out_1
    r3 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(r1, 2), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(r2, 2), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(r3, 1), 11)
    f = ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_times(ml.ml_times(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))))), '@(x,y,z)1./(1+x.^2.*y.^2.*z.^2)')
    ffch = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.ml_get(f, x, y, z)), '@(x,y,z)f(x,y,z)'))(), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(2), 2))
    xx = ml.linspace(ml.ml_neg(2), 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, xx)
    XX = _out_0
    YY = _out_1
    ZZ = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, XX, YY, ZZ), ml.ml_get(ffch, XX, YY, ZZ)))))), ml.ml_mtimes(1e5, tol)), 12)
    f = chebfun3(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'), 'vectorize')
    g = chebfun3(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 13)
    f = chebfun3(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'), 'vectorize')
    g = chebfun3(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 14)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(ml.ml_mtimes(80, x), y), z))), '@(x,y,z)sin(80*x+y+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.length(ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1)), 50), 15)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.length(ml.ml_get(ml.ml_getfield(f, 'tubes', False), ml.ML_COLON, 1)), 50), 16)
    f = chebfun(ml.ml_anon((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x)1./(1+25*x.^2)'))
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x,y,z)1./(1+25*x.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.length(ml.ml_getfield(f2, 'rows')), ml.ml_add(ml.length(f), 20)), 17)
    return pass_

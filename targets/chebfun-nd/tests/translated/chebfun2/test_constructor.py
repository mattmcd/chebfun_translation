"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(x)+sin(x.*y)')
    fstr = 'cos(x) + sin(x.*y)'
    f1 = chebfun2(f)
    f2 = chebfun2(f, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 1)
    f3 = chebfun2(fstr)
    f4 = chebfun2(fstr, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f3)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f3, f4)), tol), 3)
    f5 = chebfun2('2')
    f6 = chebfun2(ml.ml_anon((lambda x, y: 2), '@(x,y)2'))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f5, f6)), tol)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(f5, 2)), 0))), 4)
    g = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(ml.cos(x), y), ml.ml_times(x, ml.sin(y)))), '@(x,y)cos(x).*y+x.*sin(y)')
    f = chebfun2(g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(f), 2), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0.1, ml.ml_mrdivide(ml.pi, 6)), ml.feval(g, 0.1, ml.ml_mrdivide(ml.pi, 6)))), tol), 6)
    f = ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_times(ml.ml_mtimes(25, ml.ml_power(x, 2)), ml.ml_power(y, 2))))), '@(x,y)1./(1+25*x.^2.*y.^2)')
    ffch = chebfun2((lambda f=f: ml.ml_anon((lambda x, y: ml.ml_get(f, x, y)), '@(x,y)f(x,y)'))(), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2))
    xx = ml.linspace(ml.ml_neg(2), 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xx, xx)
    XX = _out_0
    YY = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, XX, YY), ml.ml_get(ffch, XX, YY))))), ml.ml_mtimes(2e4, tol)), 7)
    f = chebfun2(ml.ml_anon((lambda x, y: 1), '@(x,y)1'), 'vectorize')
    g = chebfun2(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 8)
    f = chebfun2(ml.ml_anon((lambda x, y: 1), '@(x,y)1'), 'vectorize')
    g = chebfun2(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 9)
    p = pref
    p = ml.ml_setfield(p, 'tech', trigtech)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, y)))), '@(x,y)sin(pi*x).*cos(pi*y)'), p)
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, y)))), '@(x,y)sin(pi*x).*cos(pi*y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), p)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 10)
    p = ml.ml_setfield(p, 'tech', chebtech2)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(ml.ml_mtimes(80, x), y))), '@(x,y)sin(80*x+y)'), p)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.length(ml.ml_get(ml.ml_getfield(f, 'cols', False), ml.ML_COLON, 1)), 50), 11)
    f = chebfun(ml.ml_anon((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x)1./(1+25*x.^2)'))
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))), '@(x,y)1./(1+25*x.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.length(ml.ml_getfield(f2, 'rows')), ml.ml_add(ml.length(f), 20)), 12)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)cos(pi*x.*y)'))
    frows = chebfun(ml.ml_getfield(f, 'rows'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.length(frows), ml.length(ml.ml_getfield(f, 'rows')))), 10), 13)
    return pass_

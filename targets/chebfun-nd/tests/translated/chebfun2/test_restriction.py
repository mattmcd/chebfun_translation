"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_restriction.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restriction(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    ref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*(x.^2+y.^2))')
    g = chebfun2(f)
    val = ml.ml_cell_get(g, 0, 0, 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(val, ml.ml_get(f, 0, 0))), tol), j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*(x.^2+y.^2))')
    g = chebfun2(f)
    val = ml.ml_cell_get(g, 0, 0, ml.ml_neg(0.9), 0.1)
    val = ml.ml_get(val, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(val, ml.ml_get(f, 0, 0))), tol), j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*(x.^2+y.^2))')
    g = chebfun2(f)
    val = ml.ml_dispatch('restrict', g, chebfun(ml.ml_anon((lambda t: ml.ml_add(t, ml.ml_mtimes(1e-18, 1j))), '@(t)t+1e-18*1i')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(val, chebfun((lambda f=f: ml.ml_anon((lambda x: ml.ml_get(f, x, 1e-18)), '@(x)f(x,1e-18)'))()))), tol), j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*(x.^2+y.^2))')
    g = chebfun2(f)
    ref = ml.ml_setfield(ref, 'type', '()')
    ref = ml.ml_setfield(ref, 'subs', ml.ml_cell((ml.ml_mrdivide(ml.pi, 6), ':')))
    val = ml.subsref(g, ref)
    exact = chebfun((lambda f=f: ml.ml_anon((lambda y: ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), y)), '@(y)f(pi/6,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(val, exact)), tol), j)
    j = ml.ml_add(j, 1)
    return pass_

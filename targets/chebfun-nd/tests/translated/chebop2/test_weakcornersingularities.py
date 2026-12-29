"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_weakcornersingularities.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_weakcornersingularities(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_add(ml.ml_times(ml.log(ml.sqrt(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)))), ml.sin(ml.ml_mtimes(2, ml.atan(ml.ml_rdivide(y, x))))), ml.ml_times(ml.atan(ml.ml_rdivide(y, x)), ml.cos(ml.ml_mtimes(2, ml.atan(ml.ml_rdivide(y, x)))))))), '@(x,y)(x.^2+y.^2).*(log(sqrt(x.^2+y.^2)).*sin(2*atan(y./x))+atan(y./x).*cos(2*atan(y./x)))')
    e = 1e-16
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffx', u, 2), ml.ml_dispatch('diffy', u, 2))), '@(u)diffx(u,2)+diffy(u,2)'), ml.ml_horzcat(e, ml.ml_sub(1, e), e, ml.ml_sub(1, e)))
    N = ml.ml_setfield(N, 'lbc', chebfun((lambda e=e, f=f: ml.ml_anon((lambda y: ml.ml_get(f, e, y)), '@(y)f(e,y)'))(), ml.ml_horzcat(e, ml.ml_sub(1, e))))
    N = ml.ml_setfield(N, 'rbc', chebfun((lambda e=e, f=f: ml.ml_anon((lambda y: ml.ml_get(f, ml.ml_sub(1, e), y)), '@(y)f(1-e,y)'))(), ml.ml_horzcat(e, ml.ml_sub(1, e))))
    N = ml.ml_setfield(N, 'dbc', chebfun((lambda e=e, f=f: ml.ml_anon((lambda x: ml.ml_get(f, x, e)), '@(x)f(x,e)'))(), ml.ml_horzcat(e, ml.ml_sub(1, e))))
    N = ml.ml_setfield(N, 'ubc', chebfun((lambda e=e, f=f: ml.ml_anon((lambda x: ml.ml_get(f, x, ml.ml_sub(1, e))), '@(x)f(x,1-e)'))(), ml.ml_horzcat(e, ml.ml_sub(1, e))))
    u = ml.ml_mldivide(N, 0)
    g = chebfun2(f, ml.ml_horzcat(e, ml.ml_sub(1, e), e, ml.ml_sub(1, e)))
    x = ml.ml_mrdivide(ml.pi, 6)
    y = ml.ml_mrdivide(ml.pi, 12)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(g, x, y), ml.ml_get(u, x, y))), tol), 1)
    x = 0.8
    y = 0.23
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(g, x, y), ml.ml_get(u, x, y))), tol), 2)
    return pass_

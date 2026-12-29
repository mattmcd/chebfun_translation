"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_integralEqns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integralEqns(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    F = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)+sin(y)'))
    v = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'))
    g = ml.ml_dispatch('fred', F, v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_mtimes(ml.ml_mtimes(2, ml.sin(1)), ml.cos(x))), '@(x)2*sin(1)*cos(x)')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    g = ml.ml_dispatch('fred', ml.ml_ctranspose(F), v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(2, ml.sin(1)), ml.sin(x)), 1), ml.ml_mtimes(ml.sin(1), ml.cos(1)))), '@(x)2*sin(1)*sin(x)+1+sin(1)*cos(1)')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    F = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)+sin(y)'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(2), 0))
    v = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'), ml.ml_horzcat(ml.ml_neg(2), 0))
    g = ml.ml_dispatch('fred', F, v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_sub(ml.ml_mtimes(ml.sin(2), ml.cos(x)), ml.ml_mrdivide(ml.ml_power(ml.sin(2), 2), 2))), '@(x)sin(2)*cos(x)-sin(2).^2/2'), ml.ml_horzcat(ml.ml_neg(3), 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    v = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'), ml.ml_horzcat(ml.ml_neg(3), 4))
    g = ml.ml_dispatch('fred', ml.ml_ctranspose(F), v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_add(ml.sin(3), ml.sin(4)), ml.sin(x)), ml.ml_mtimes(0.25, ml.ml_add(ml.ml_add(14, ml.sin(6)), ml.sin(8))))), '@(x)(sin(3)+sin(4))*sin(x)+.25*(14+sin(6)+sin(8))'), ml.ml_horzcat(ml.ml_neg(2), 0)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    F = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)+sin(y)'))
    v = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'))
    g = ml.ml_dispatch('volt', F, v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(0.25, ml.ml_sub(ml.cos(2), ml.cos(ml.ml_mtimes(2, x)))), ml.ml_times(ml.ml_add(ml.sin(x), ml.sin(1)), ml.cos(x)))), '@(x).25*(cos(2)-cos(2*x))+(sin(x)+sin(1)).*cos(x)')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    g = ml.ml_dispatch('volt', ml.ml_ctranspose(F), v)
    exact = ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_times(ml.sin(x), ml.ml_add(ml.sin(x), ml.sin(1))), ml.ml_mtimes(0.25, ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, x), ml.sin(ml.ml_mtimes(2, x))), 2), ml.sin(2))))), '@(x)sin(x).*(sin(x)+sin(1))+.25*(2*x+sin(2*x)+2+sin(2))')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), j)
    j = ml.ml_add(j, 1)
    K = ml.ml_anon((lambda s, t: ml.exp(ml.ml_neg(ml.abs(ml.ml_sub(s, t))))), '@(s,t)exp(-abs(s-t))')
    F = ml.ml_dispatch('fred', K, domain(ml.ml_horzcat(ml.ml_neg(1), 1)))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(F, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))), j)
    j = ml.ml_add(j, 1)
    return pass_

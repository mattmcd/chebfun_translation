"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_optimization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_optimization(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tt = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    Battery = ml.ml_cell((ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)cos(pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)cos(2*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x), y))), '@(x,y)cos(3*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x), y))), '@(x,y)cos(4*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x), y))), '@(x,y)cos(5*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(6, ml.pi), x), y))), '@(x,y)cos(6*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(7, ml.pi), x), y))), '@(x,y)cos(7*pi*x.*y)'), ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.ml_mtimes(0, ml.pi), ml.ml_power(ml.ml_sub(x, y), 2)))), '@(x,y)cos(0*pi*(x-y).^2)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.pi, ml.ml_power(ml.ml_sub(x, y), 2)))), '@(x,y)cos(pi*(x-y).^2)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_power(ml.ml_sub(x, y), 2)))), '@(x,y)cos(2*pi*(x-y).^2)'), ml.ml_anon((lambda x, y: ml.exp(ml.ml_times(ml.sin(ml.ml_rdivide(ml.ml_mtimes(4, ml.pi), ml.ml_add(1, x))), ml.sin(ml.ml_rdivide(ml.ml_mtimes(4, ml.pi), ml.ml_add(1, y)))))), '@(x,y)exp(sin(4*pi./(1+x)).*sin(4*pi./(1+y)))'), ml.ml_anon((lambda x, y: ml.log(ml.ml_add(1, ml.ml_times(x, y)))), '@(x,y)log(1+x.*y)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), ml.sin(ml.ml_mtimes(ml.pi, y)))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), y), ml.sin(ml.ml_mtimes(ml.pi, x)))))), '@(x,y)cos(2*pi*x.*sin(pi*y))+cos(2*pi*y.*sin(pi*x))'), ml.ml_anon((lambda x, y: ml.ml_rdivide(ml.ml_sub(1, ml.ml_times(x, y)), ml.ml_add(ml.ml_add(1, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)(1-x.*y)./(1+x.^2+y.^2)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, y), ml.ml_power(x, 2))))), '@(x,y)cos(pi*x.*y.^2).*cos(pi*y.*x.^2)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), y), ml.ml_power(x, 2))))), '@(x,y)cos(2*pi*x.*y.^2).*cos(2*pi*y.*x.^2)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x), ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), y), ml.ml_power(x, 2))))), '@(x,y)cos(3*pi*x.*y.^2).*cos(3*pi*y.*x.^2)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_rdivide(ml.ml_sub(x, y), ml.ml_add(ml.ml_sub(2, ml.ml_power(x, 2)), ml.ml_power(y, 2))), ml.ml_rdivide(ml.ml_sub(y, x), ml.ml_add(ml.ml_sub(2, ml.ml_power(y, 2)), ml.ml_power(x, 2))))), '@(x,y)(x-y)./(2-x.^2+y.^2)+(y-x)./(2-y.^2+x.^2)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.exp(ml.ml_times(ml.ml_neg(y), ml.ml_power(x, 2))), ml.exp(ml.ml_times(ml.ml_neg(x), ml.ml_power(y, 2))))), '@(x,y)exp(-y.*x.^2)+exp(-x.*y.^2)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.exp(ml.ml_rdivide(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_add(1, ml.ml_power(y, 2)))), ml.exp(ml.ml_rdivide(ml.ml_sub(1, ml.ml_power(y, 2)), ml.ml_add(1, ml.ml_power(x, 2)))))), '@(x,y)exp((1-x.^2)./(1+y.^2))+exp((1-y.^2)./(1+x.^2))'), ml.ml_anon((lambda x, y: ml.ml_power(10, ml.ml_times(ml.ml_neg(x), y))), '@(x,y)10.^(-x.*y)'), ml.ml_anon((lambda x, y: ml.ml_power(10, ml.ml_times(ml.ml_mtimes(ml.ml_neg(10), x), y))), '@(x,y)10.^(-10*x.*y)'), ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(x, y))), '@(x,y)sin(x+y)')))
    Maxi = ml.ml_vertcat(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ml.exp(1), ml.log(2), 2, 1, 1, 1, 1, ml.ml_mrdivide(2, 3), 2, ml.ml_mtimes(2, ml.exp(1)), 1, 1, 1)
    Mini = ml.ml_vertcat(ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), 0, 1, ml.ml_neg(1), ml.ml_neg(1), ml.exp(ml.ml_neg(1)), 0, ml.ml_neg(2), 0, ml.ml_neg(0.132504231754118), ml.ml_neg(0.449023014530046), ml.ml_neg(0.805912853597402), 0, ml.ml_mtimes(2, ml.exp(ml.ml_neg(1))), 2, ml.ml_mpower(10, ml.ml_neg(1)), ml.ml_mpower(10, ml.ml_neg(10)), 0)
    tt = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(Battery))):
        f = ml.ml_cell_get(Battery, jj)
        g = chebfun2(f, ml.ml_horzcat(0, 1, 0, 1))
        s = ml.tic()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax2', g)
        Y = _out_0
        X = _out_1
        t = ml.toc(s)
        tt = ml.ml_set_cow(tt, t, jj)
        err = ml.ml_set_cow(err, ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(Y, 1), ml.ml_get(Mini, jj))), ml.norm(ml.ml_sub(ml.ml_get(Y, 2), ml.ml_get(Maxi, jj)))), jj)
    pass_ = ml.ml_lt(err, tol)
    return pass_

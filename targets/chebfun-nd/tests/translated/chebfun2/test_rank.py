"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rank(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    j = 1
    C = 100
    f = (lambda C=C: ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 2)), 2))))), '@(x,y)1./(1+C*(x.^2-y.^2).^2)'))()
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    C = 100
    f = (lambda C=C: ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_sub(0.5, ml.ml_power(x, 2)), ml.ml_power(y, 2)), 2))))), '@(x,y)1./(1+C*(.5-x.^2-y.^2).^2)'))()
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    C = 1000
    f = (lambda C=C: ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, 0.5), 2), ml.ml_power(ml.ml_add(y, 0.5), 2)), ml.ml_power(ml.ml_add(x, 0.5), 2)), ml.ml_power(ml.ml_sub(y, 0.5), 2)))))), '@(x,y)1./(1+C*((x-.5).^2.*(y+.5).^2.*(x+.5).^2.*(y-.5).^2))'))()
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(10, ml.ml_add(ml.ml_power(x, 2), y))), ml.sin(ml.ml_mtimes(10, ml.ml_add(x, ml.ml_power(y, 2)))))), '@(x,y)cos(10*(x.^2+y)).*sin(10*(x+y.^2))')
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.ml_times(ml.real(ml.airy(ml.ml_mtimes(5, ml.ml_add(x, ml.ml_power(y, 2))))), ml.real(ml.airy(ml.ml_mtimes(ml.ml_neg(5), ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))))), '@(x,y)real(airy(5*(x+y.^2))).*real(airy(-5*(x.^2+y.^2)))')
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_rdivide(ml.ml_times(ml.tanh(ml.ml_mtimes(10, x)), ml.tanh(ml.ml_mtimes(10, y))), ml.ml_power(ml.tanh(10), 2)), ml.cos(ml.ml_mtimes(5, x)))), '@(x,y)tanh(10*x).*tanh(10*y)./tanh(10).^2+cos(5*x)')
    f = chebfun2(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    return pass_

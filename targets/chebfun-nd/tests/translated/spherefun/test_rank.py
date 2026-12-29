"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rank(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    j = 1
    C = 10
    f = (lambda C=C: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_add(ml.ml_power(z, 2), ml.ml_power(ml.ml_sub(x, 1), 2)), ml.ml_power(y, 2)), 2))))), '@(x,y,z)1./(1+C*(z.^2+(x-1).^2-y.^2).^2)'))()
    f = spherefun(f)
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
    f = (lambda C=C: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(z, 1), 2), ml.ml_power(x, 2)), ml.ml_power(y, 2)), 2))))), '@(x,y,z)1./(1+C*((z-1).^2+x.^2-y.^2).^2)'))()
    f = spherefun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.cos(ml.ml_mtimes(10, ml.ml_add(ml.ml_power(x, 2), z))), ml.sin(ml.ml_mtimes(10, ml.ml_add(x, ml.ml_power(y, 2)))))), '@(x,y,z)cos(10*(x.^2+z)).*sin(10*(x+y.^2))')
    f = spherefun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    j = ml.ml_add(j, 1)
    f = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.tanh(ml.ml_mtimes(20, x)), ml.tanh(ml.ml_mtimes(10, y))), ml.cos(ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_mtimes(50, z), x), y), 1)))), '@(x,y,z)tanh(20*x).*tanh(10*y).*cos(50*z.*x.*y+1)')
    f = spherefun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, j)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, j)
    return pass_

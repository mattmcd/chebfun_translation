"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rank() -> Any:
    pass_ = ml.ml_empty()
    C = 10
    f = (lambda C=C: ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 1), 2), ml.ml_power(y, 2)), 2))))), '@(x,y)1./(1+C*((x-1).^2-y.^2).^2)'))()
    f = diskfun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    C = 100
    f = (lambda C=C: ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 2)), 2))))), '@(x,y)1./(1+C*(x.^2-y.^2).^2)'))()
    f = diskfun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, 2)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    f = ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(10, ml.ml_power(x, 2))), ml.sin(ml.ml_mtimes(10, ml.ml_add(x, ml.ml_power(y, 2)))))), '@(x,y)cos(10*(x.^2)).*sin(10*(x+y.^2))')
    f = diskfun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, 3)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 3)
    f = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.tanh(ml.ml_mtimes(20, x)), ml.tanh(ml.ml_mtimes(10, y))), ml.cos(ml.ml_add(ml.ml_times(ml.ml_mtimes(50, x), y), 1)))), '@(x,y)tanh(20*x).*tanh(10*y).*cos(50*x.*y+1)')
    f = diskfun(f)
    k = ml.length(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_le(k, ml.min(m, n))):
        pass_ = ml.ml_set_cow(pass_, 1, 4)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 4)
    return pass_

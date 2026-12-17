"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_maxnorm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_maxnorm(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    T = 30
    N = chebop(0, T)
    t = chebfun('t', ml.ml_horzcat(0, T))
    N = ml.ml_setfield(N, 'maxnorm', 10)
    N = ml.ml_setfield(N, 'op', (lambda t, y: ml.ml_sub(ml.ml_add(ml.diff(y, 2), y), ml.ml_mtimes(0.088, ml.ml_mpower(y, 3)))))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(ml.ml_neg(1), 0))
    y = ml.ml_mldivide(N, ml.sin(ml.ml_mtimes(0.05, t)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(y)), 1)
    T = 30
    N = chebop(0, T)
    t = chebfun('t', ml.ml_horzcat(0, T))
    N = ml.ml_setfield(N, 'maxnorm', 10)
    N = ml.ml_setfield(N, 'op', (lambda t, y: ml.ml_sub(ml.ml_add(ml.diff(y, 2), y), ml.ml_mtimes(0.09, ml.ml_mpower(y, 3)))))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(ml.ml_neg(1), 0))
    y = ml.ml_mldivide(N, ml.sin(ml.ml_mtimes(0.05, t)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(y, ml.inf), ml.ml_mtimes(10, 1.001))) and ml.ml_bool(ml.isnan(y))), 2)
    T = 30
    N = chebop(0, T)
    t = chebfun('t', ml.ml_horzcat(0, T))
    N = ml.ml_setfield(N, 'maxnorm', 15)
    N = ml.ml_setfield(N, 'op', (lambda t, y: ml.ml_sub(ml.ml_add(ml.diff(y, 2), y), ml.ml_mtimes(0.09, ml.ml_mpower(y, 3)))))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(ml.ml_neg(1), 0))
    y = ml.ml_mldivide(N, ml.sin(ml.ml_mtimes(0.05, t)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(y, ml.inf), ml.ml_mtimes(15, 1.001))) and ml.ml_bool(ml.ml_gt(ml.norm(y, ml.inf), 14)))) and ml.ml_bool(ml.isnan(y))), 3)
    pass_ = ml.ml_set(pass_, 1, 4)
    pass_ = ml.ml_set(pass_, 1, 5)
    N = chebop((lambda t, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_sub(ml.diff(u), ml.ml_times(2, u)), ml.ml_times(u, v)), ml.ml_sub(ml.ml_add(ml.diff(v), v), ml.ml_times(u, v)))), ml.ml_horzcat(0, 10))
    N = ml.ml_setfield(N, 'lbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 0.5), ml.ml_sub(v, 1))))
    N = ml.ml_setfield(N, 'maxnorm', ml.ml_horzcat(1, 5))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, N, 0)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(u, ml.inf), 0.9999)) or ml.ml_bool(ml.ml_lt(ml.norm(v, ml.inf), ml.ml_mtimes(5, 0.9999))))) and ml.ml_bool(ml.isnan(u)))) and ml.ml_bool(ml.isnan(v))), 6)
    return pass_

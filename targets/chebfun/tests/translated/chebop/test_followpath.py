"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_followpath.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_followpath(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    H = ml.ml_empty()
    N = ml.ml_empty()
    pass_ = ml.zeros(1, 4)
    N = chebop((lambda x, u, lam: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(lam, ml.exp(u)))), ml.ml_horzcat(0, 1))
    N = ml.ml_setfield(N, 'lbc', (lambda u, lam: u))
    N = ml.ml_setfield(N, 'rbc', (lambda u, lam: u))
    lam0 = 0.01
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'followpath', N, lam0, 'maxstepno', 6)
        u = _out_0
        lamvec = _out_1
        pass_ = ml.ml_set(pass_, 1, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.rethrow(ME)
    try:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'followpath', N, lam0, 'measure', (lambda u: ml.ml_get(u, 0.5)), 'maxstepno', 5)
        u = _out_0
        lamvec = _out_1
        mvec = _out_2
        pass_ = ml.ml_set(pass_, 1, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.rethrow(ME)
    d = ml.ml_horzcat(0, 1)
    ep = ml.ml_mpower(2, ml.ml_neg(2))
    N = chebop((lambda ep=ep: (lambda x, u: ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ep, 2)), ml.diff(u, 2)), ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 0.75), ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 3.75)))))(), d)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u0 = ml.ml_mldivide(N, 0)
    N = chebop((lambda ep=ep: (lambda x, u, lam: ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ep, 2)), ml.diff(u, 2)), ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 0.75), ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 3.75)))))(), d)
    lam0 = ml.feval(ml.diff(u0), ml.ml_get(d, 2))
    N = ml.ml_setfield(N, 'lbc', (lambda u, lam: u))
    N = ml.ml_setfield(N, 'rbc', (lambda u, lam: ml.ml_sub(ml.diff(u), lam)))
    try:
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'followpath', N, lam0, 'maxstepno', 6, 'uinit', u0, 'measure', (lambda u: ml.ml_get(u, 1)), 'stepmax', 1, 'stepmax', 0.1)
        u = _out_0
        lamvec = _out_1
        mvec = _out_2
        lamfun = _out_3
        mfun = _out_4
        pass_ = ml.ml_set(pass_, 1, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.rethrow(ME)
    ep = ml.ml_mpower(2, ml.ml_neg(2))
    H = chebop((lambda x, u, lam: ml.ml_add(ml.ml_mtimes(ml.ml_neg(lam), ml.diff(u, 2)), ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 0.75), ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 3.75)))), ml.ml_horzcat(0, 1))
    lam0 = ml.ml_mpower(ep, 2)
    H = ml.ml_setfield(H, 'lbc', (lambda u, lam: u))
    H = ml.ml_setfield(H, 'rbc', (lambda u, lam: u))
    measure = (lambda u: ml.norm(ml.diff(u), ml.inf))
    try:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'followpath', H, lam0, 'measure', measure, 'direction', ml.ml_neg(1), 'stopfun', (lambda u, lam: ml.ml_lt(lam, 2e-2)), 'stepmax', 0.1)
        u = _out_0
        lamvec = _out_1
        mvec = _out_2
        pass_ = ml.ml_set(pass_, 1, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.rethrow(ME)
    return pass_

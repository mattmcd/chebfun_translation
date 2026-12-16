"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_ivp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ivp(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.ode15s, vdp1, ml.ml_horzcat(0, 5), ml.ml_vertcat(2, 0))
    t = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode15s, vdp1, ml.ml_horzcat(0, 5), ml.ml_vertcat(2, 0))
    tm = _out_0
    ym = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ym, ml.feval(y, tm))))), 2e-2), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.ode45, vdp1, ml.ml_horzcat(0, 5), ml.ml_vertcat(2, 0))
    t = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode45, vdp1, ml.ml_horzcat(0, 5), ml.ml_vertcat(2, 0))
    tm = _out_0
    ym = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ym, ml.feval(y, tm))))), 1e-2), 2)
    opts = ml.odeset('RelTol', 1e-6)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.ode113, vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
    t = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode113, vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
    tm = _out_0
    ym = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ym, ml.feval(y, tm))))), 1e-5), 3)
    if ml.ml_bool(ml.verLessThan('matlab', '9.11')):
        pass_ = ml.ml_set(pass_, ml.true, ml.ml_colon(4, 5))
    else:
        opts = ml.odeset('RelTol', 1e-6)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.ode78, vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
        t = _out_0
        y = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ode78', vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
        tm = _out_0
        ym = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ym, ml.feval(y, tm))))), 1e-5), 4)
        opts = ml.odeset('RelTol', 1e-6)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.ode89, vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
        t = _out_0
        y = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ode89', vdp1, ml.ml_horzcat(0, 20), ml.ml_vertcat(2, 0), opts)
        tm = _out_0
        ym = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ym, ml.feval(y, tm))))), 1e-5), 5)
    f = (lambda x, u: ml.ml_mtimes(1j, u))
    d = ml.ml_horzcat(0, 1)
    soln = ml.exp(1j)
    y = chebfun.ode15s(f, d, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, 1), soln)), 2e-2), 6)
    y = chebfun.ode45(f, d, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, 1), soln)), 2e-2), 7)
    y = chebfun.ode113(f, d, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, 1), soln)), 2e-2), 8)
    if ml.ml_bool(ml.verLessThan('matlab', '9.11')):
        pass_ = ml.ml_set(pass_, ml.true, ml.ml_colon(9, 10))
    else:
        y = chebfun.ode78(f, d, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, 1), soln)), 2e-2), 9)
        y = chebfun.ode89(f, d, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, 1), soln)), 2e-2), 10)
    return pass_

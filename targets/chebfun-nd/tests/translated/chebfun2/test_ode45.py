"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_ode45.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ode45(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    t0 = 0
    Tend = 30
    F = chebfun2v(ml.ml_anon((lambda h, hp: hp), '@(h,hp)hp'), ml.ml_anon((lambda h, hp: ml.ml_sub(ml.ml_neg(1), ml.ml_mtimes(0.01, hp))), '@(h,hp)-1-.01*hp'), ml.ml_anon((lambda h, hp: ml.ml_add(1, ml.ml_mtimes(0, h))), '@(h,hp)1+0*h'), ml.ml_horzcat(0, 30, 0, 2))
    u0 = ml.ml_horzcat(2, 0, 0)
    options = ml.odeset('RelTol', ml.ml_mtimes(100, ml.eps), 'events', p1Event1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode45, F, ml.ml_horzcat(t0, Tend), u0, options)
    T = _out_0
    Y = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Y, 0, 1), ml.ml_get(u0, 1))), 1e-3), 1)
    pass_ = ml.ml_set_cow(pass_, 1, 2)
    try:
        g = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
        A = ml.ml_vertcat(ml.ml_horzcat(2, ml.ml_neg(2)), ml.ml_horzcat(0, 1))
        G = ml.ml_mtimes(A, g)
        T = ml.ml_horzcat(0, 1)
        initvals = ml.ml_vertcat(ml.ml_horzcat(0.1, 0.05), ml.ml_horzcat(ml.ml_neg(0.1), ml.ml_neg(0.05)), ml.ml_horzcat(ml.ml_neg(0.1), ml.ml_neg(0.05)), ml.ml_horzcat(ml.ml_neg(0.1), 0), ml.ml_horzcat(0.1, 0))
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(initvals, 1))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode45, G, T, ml.ml_get(initvals, k, ml.ML_COLON))
            ignored = _out_0
            y = _out_1
        initvals = ml.ml_vertcat(ml.ml_horzcat(0.1, 0.1), ml.ml_horzcat(ml.ml_neg(0.1), ml.ml_neg(0.1)))
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(initvals, 1))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ode45, G, ml.ml_mrdivide(ml.ml_mtimes(2, T), 3), ml.ml_get(initvals, k, ml.ML_COLON))
            ignored = _out_0
            y = _out_1
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    return pass_

def p1Event1(t: Any = _UNSET, y: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        value = ml.ml_empty()
        isTerminal = ml.ml_empty()
        direction = ml.ml_empty()
        value = ml.ml_sub(ml.ml_get(y, 1), ml.ml_get(y, 3))
        isTerminal = 1
        direction = 0
        return ml.ml_return_n(_nargout, value, isTerminal, direction)

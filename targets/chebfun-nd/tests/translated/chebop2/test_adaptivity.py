"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_adaptivity.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_adaptivity(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    state = ml.warning()
    ml.warning('off', 'CHEBFUN:CHEBOP2:chebop2:experimental')
    d = ml.ml_horzcat(ml.ml_neg(5), 1, 0, 0.1)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u), ml.ml_dispatch('diffx', u, 3))), '@(u)diffy(u)+diffx(u,3)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_power(x, 2)))), '@(x)exp(-10*x.^2)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t, u: ml.ml_vertcat(u, ml.diff(u))), '@(t,u)[u;diff(u)]'))
    N = ml.ml_setfield(N, 'lbc', 0)
    u1 = ml.ml_mldivide(N, 0, 200, ml.inf)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, u1)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(m, 200), 1)
    u2 = ml.ml_mldivide(N, 0, 200, 200)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, u2)
    m = _out_0
    n = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(m, 200), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(n, 200), 3)
    u3 = ml.ml_mldivide(N, 0, ml.inf, 200)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, u2)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(n, 200), 4)
    u4 = ml.ml_mldivide(N, 0, 10, 10)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, u4)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(m, 10), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(n, 10), 6)
    u4 = ml.ml_mldivide(N, 0, 6, 10)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, u4)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(n, 10), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(m, 6), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u1, u2)), ml.ml_mtimes(20, ml.sqrt(tol))), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u2, u3)), ml.ml_mtimes(20, ml.sqrt(tol))), 10)
    ml.warning(state)
    return pass_

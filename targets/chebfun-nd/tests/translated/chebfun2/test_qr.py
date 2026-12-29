"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_qr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    x = chebpts(100)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(10, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)1./(10+x.^2+y.^2)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f)
    Q = _out_0
    R = _out_1
    E = _out_2
    g = ml.ml_mtimes(Q, R)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, x), ml.ml_dispatch('fevalm', g, x, x))), ml.sqrt(tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), ml.eye(ml.size(Q, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.tril(ml.ml_get(R, ml.ML_COLON, E), ml.ml_neg(1))), tol), j)
    j = ml.ml_add(j, 1)
    x = chebpts(100, ml.ml_horzcat(ml.ml_neg(2.1), 4.3))
    y = chebpts(100, ml.ml_horzcat(ml.ml_neg(1), 0.3))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(10, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)1./(10+x.^2+y.^2)'), ml.ml_horzcat(ml.ml_neg(2.1), 4.3, ml.ml_neg(1), 0.3))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f)
    Q = _out_0
    R = _out_1
    E = _out_2
    g = ml.ml_mtimes(Q, R)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, y), ml.ml_dispatch('fevalm', g, x, y))), ml.sqrt(tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), ml.eye(ml.size(Q, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.tril(ml.ml_get(R, ml.ML_COLON, E), ml.ml_neg(1))), tol), j)
    j = ml.ml_add(j, 1)
    Q1 = ml.qr(f)
    Q2 = ml.qr(f, 0)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q3 = _out_0
    R3 = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f, 0)
    Q4 = _out_0
    R4 = _out_1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f, 'vector')
    Q5 = _out_0
    R5 = _out_1
    E1 = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f)
    Q6 = _out_0
    R6 = _out_1
    E2 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Q1, Q2)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Q2, Q3)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Q3, Q4)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Q4, Q5)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Q5, Q6)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(R3, R4)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(R4, R5)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(R5, R6)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(E1, E2)), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.exp(ml.ml_times(x, y)))), '@(x,y)sin(exp(x.*y))'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.imag(Q)), 0), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.imag(R)), 0), j)
    j = ml.ml_add(j, 1)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_qr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    Aq = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    A = chebfun((lambda x: ml.ml_horzcat(x, ml.ml_mtimes(1j, x), ml.ml_add(1, ml.ml_mtimes(0, x)), ml.ml_add(ml.ml_add(1, 1j), ml.ml_mtimes(0, x)), ml.ml_mtimes(ml.ml_sub(2, 1j), x))), ml.ml_horzcat(0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.rank(A), 2), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A)
    Q = _out_0
    R = _out_1
    tol = ml.eps
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.cond(Q), 1)), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(Q, R))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 3)
    Aq = ml.ml_dispatch('cheb2quasi', A)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Aq)
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 4)
    A = ml.ml_set(A, ml.feval(A, 0.5), 0.5, ml.ML_COLON)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.rank(A), 2), 5)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A)
    Q = _out_0
    R = _out_1
    tol = ml.eps
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.cond(Q), 1)), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(Q, R))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 7)
    Aq = ml.ml_set(Aq, ml.ml_get(A, 0.5, 1), 0.5, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Aq)
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 8)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(Q, R))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 9)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_dispatch('cheb2quasi', f))
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 10)
    f = chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(Q, R))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 11)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_dispatch('cheb2quasi', f))
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 12)
    p = pref
    p = ml.ml_setfield(p, 'tech', chebtech1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), p)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'chebtech1')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(Q, R))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 13)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_dispatch('cheb2quasi', f))
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 14)
    p = pref
    p = ml.ml_setfield(p, 'tech', chebtech1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), p)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'chebtech1')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(Q, R))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 13)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_dispatch('cheb2quasi', f))
    Q2 = _out_0
    R2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_dispatch('normest', ml.ml_sub(Q, Q2)), ml.norm(ml.ml_sub(R, R2))), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))), 14)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, chebfun(0, ml.ml_horzcat(0, 3)))
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(R, 0)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(Q), Q), 1)), ml.ml_mtimes(1e-13, ml.ml_mrdivide(tol, ml.eps))))), 15)
    return pass_

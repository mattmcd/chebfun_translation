"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_paramODE_linearization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_paramODE_linearization() -> Any:
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    L = ml.ml_empty()
    tol = 1e-10
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun((lambda x: x), dom)
    A = chebop((lambda x, u, c: ml.diff(u)), dom)
    A = ml.ml_setfield(A, 'bc', (lambda x, u, c: ml.ml_vertcat(ml.ml_get(u, ml.ml_neg(1)), ml.ml_sub(ml.ml_get(u, 0), c))))
    f = chebfun(ml.exp)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, f))
    u = _out_0
    c = _out_1
    err = ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(A, u, c), f)), ml.norm(ml.ml_get(ml.ml_getfield(A, 'bc', False), x, u, c)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(c))), 2, 1)
    A = chebop((lambda x, u, c: ml.diff(u)), dom)
    A = ml.ml_setfield(A, 'bc', (lambda x, u, c: ml.ml_sub(ml.ml_get(u, 0), c)))
    A = ml.ml_setfield(A, 'lbc', (lambda u, c: u))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, f))
    u = _out_0
    c = _out_1
    err = ml.ml_add(ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(A, u, c), f)), ml.norm(ml.ml_get(ml.ml_getfield(A, 'bc', False), x, u, c))), ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(A, 'lbc', False), u, c), ml.ml_neg(1))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(c))), 2, 2)
    dom = ml.ml_horzcat(0, 1)
    x = chebfun((lambda x: x), dom)
    op = (lambda x, u, p: ml.ml_add(ml.ml_add(ml.diff(u, 2), u), p))
    bc = (lambda x, u, p: ml.ml_vertcat(ml.ml_get(u, 0), ml.ml_sub(ml.ml_get(u, 1), 2), ml.ml_sub(ml.feval(ml.diff(u), 0), p)))
    A = chebop(op, dom, bc)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_add(ml.norm(ml.ml_get(A, u, p)), ml.norm(ml.ml_get(ml.ml_getfield(A, 'bc', False), x, u, p)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 3)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 3)
    op = (lambda x, u, p: ml.ml_add(ml.ml_add(ml.diff(u, 2), u), p))
    lbc = (lambda u, p: ml.ml_vertcat(u, ml.ml_sub(ml.diff(u), p)))
    rbc = (lambda u, p: ml.ml_sub(u, 2))
    A = chebop(op, ml.ml_horzcat(0, 1))
    A = ml.ml_setfield(A, 'lbc', lbc)
    A = ml.ml_setfield(A, 'rbc', rbc)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_add(ml.ml_add(ml.norm(ml.ml_get(A, u, p)), ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(A, 'lbc', False), u, p), 0))), ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(A, 'rbc', False), u, p), 1)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 4)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 4)
    op = (lambda x, u, p: ml.ml_add(ml.diff(u, 2), u))
    bc = (lambda x, u, p: ml.ml_vertcat(ml.ml_get(u, 0), ml.ml_sub(ml.ml_get(u, 1), 2), ml.ml_sub(ml.feval(ml.diff(u), 0), p)))
    x = chebfun((lambda x: x), ml.ml_horzcat(0, 1))
    init = ml.ml_vertcat(ml.ml_mtimes(0, x), 0)
    A = chebop(op, ml.ml_horzcat(0, 1), bc, init)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_add(ml.norm(ml.ml_get(A, u, p)), ml.norm(ml.ml_get(ml.ml_getfield(A, 'bc', False), x, u, p)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 5)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 5)
    L = chebop((lambda x, u, p: ml.ml_sub(ml.diff(u), 1)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'lbc', (lambda u, p: u))
    L = ml.ml_setfield(L, 'rbc', (lambda u, p: ml.ml_sub(u, p)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(L, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_add(ml.ml_add(ml.norm(ml.ml_get(L, u, p)), ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(L, 'lbc', False), u, p), ml.ml_neg(1)))), ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(L, 'rbc', False), u, p), 1)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 6)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 6)
    L = chebop((lambda x, u, p: ml.ml_sub(ml.diff(u), 1)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'bc', (lambda x, u, p: ml.ml_vertcat(ml.ml_get(u, ml.ml_neg(1)), ml.ml_sub(ml.ml_get(u, 1), p))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(L, 0))
    u = _out_0
    p = _out_1
    x = chebfun((lambda x: x))
    err = ml.ml_add(ml.norm(ml.ml_get(L, u, p)), ml.norm(ml.ml_get(ml.ml_getfield(L, 'bc', False), x, u, p)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 7)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 7)
    L = chebop((lambda x, u, p: ml.ml_sub(ml.diff(u), p)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'bc', (lambda x, u, p: ml.ml_vertcat(ml.ml_get(u, ml.ml_neg(1)), ml.ml_sub(ml.ml_get(u, 1), 2))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(L, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_add(ml.norm(ml.ml_get(L, u, p)), ml.norm(ml.ml_get(ml.ml_getfield(L, 'bc', False), x, u, p)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1, 8)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(u, 'chebfun')) and ml.ml_bool(ml.isnumeric(p))), 2, 8)
    return pass_

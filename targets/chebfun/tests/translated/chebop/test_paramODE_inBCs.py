"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_paramODE_inBCs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_paramODE_inBCs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(pref, 'bvpTol'))
    dom = ml.ml_horzcat(0, 1)
    x = chebfun((lambda x: x), dom)
    op = (lambda x, u, p: ml.ml_add(ml.diff(u, 2), u))
    bc = (lambda x, u, p: ml.ml_vertcat(ml.ml_get(u, 0), ml.ml_sub(ml.ml_get(u, 1), 2), ml.ml_sub(ml.feval(ml.diff(u), 0), p)))
    A = chebop(op, ml.ml_horzcat(0, 1), bc)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(A, 0))
    u = _out_0
    p = _out_1
    res1 = ml.ml_get(A, x, u, p)
    err = ml.ml_set(err, ml.ml_add(ml.norm(res1), ml.norm(ml.ml_get(bc, x, u, p))), 1)
    L = chebop((lambda t, x, p: ml.ml_sub(ml.diff(x), 1)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'lbc', (lambda x, p: x))
    L = ml.ml_setfield(L, 'rbc', (lambda x, p: ml.ml_sub(x, p)))
    U = ml.ml_mldivide(L, 0)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, U)
    u = _out_0
    p = _out_1
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(u, chebfun(ml.ml_vertcat(0, 2)))), ml.norm(ml.ml_sub(p, 2))), 2)
    L = chebop((lambda t, x, p: ml.ml_sub(ml.diff(x), 1)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'bc', (lambda t, x, p: ml.ml_vertcat(ml.ml_get(x, ml.ml_neg(1)), ml.ml_sub(ml.ml_get(x, 1), p))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(L, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(u, chebfun(ml.ml_vertcat(0, 2)))), ml.norm(ml.ml_sub(p, 2))), 3)
    L = chebop((lambda t, x, p: ml.ml_sub(ml.diff(x), p)), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = ml.ml_setfield(L, 'bc', (lambda t, x, p: ml.ml_vertcat(ml.ml_get(x, ml.ml_neg(1)), ml.ml_sub(ml.ml_get(x, 1), 2))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_mldivide(L, 0))
    u = _out_0
    p = _out_1
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(u, chebfun(ml.ml_vertcat(0, 2)))), ml.norm(ml.ml_sub(p, 1))), 4)
    pass_ = ml.ml_lt(err, tol)
    return pass_

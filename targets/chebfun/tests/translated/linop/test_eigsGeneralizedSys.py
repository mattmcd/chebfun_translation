"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_eigsGeneralizedSys.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigsGeneralizedSys(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    diffOp = operatorBlock.diff(dom)
    I = operatorBlock.eye(dom)
    Z = operatorBlock.zeros(dom)
    ev = functionalBlock.eval(dom)
    z = functionalBlock.zero(dom)
    A = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(diffOp, 2), diffOp), ml.ml_horzcat(diffOp, ml.ml_mpower(diffOp, 2)))
    B = ml.ml_vertcat(ml.ml_horzcat(I, diffOp), ml.ml_horzcat(diffOp, I))
    A = linop(A)
    A = ml.ml_dispatch('addbc', A, ml.ml_horzcat(ml.ml_get(ev, ml.ml_neg(1)), z))
    A = ml.ml_dispatch('addbc', A, ml.ml_horzcat(ml.ml_get(ev, 1), z))
    A = ml.ml_dispatch('addbc', A, ml.ml_horzcat(z, ml.ml_get(ev, ml.ml_neg(1))))
    A = ml.ml_dispatch('addbc', A, ml.ml_horzcat(z, ml.ml_get(ev, 1)))
    B = linop(B)
    e_true = ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(3), 3, ml.ml_neg(3), 3))))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 12, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true)), 1, 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 2)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 12, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true)), 1, 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 4)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 12, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true)), 1, 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 6)
    tolVals = 6e-9
    tolFuns = 4e-7
    tol = ml.repmat(ml.ml_horzcat(tolVals, tolFuns), 1, 3)
    pass_ = ml.ml_lt(err, ml.ml_mtimes(10, tol))
    return pass_

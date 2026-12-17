"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_eigsGeneralized.m via matlab-backends (NumPy)."""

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

def test_eigsGeneralized(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    diffOp = operatorBlock.diff(dom)
    ev = functionalBlock.eval(dom)
    A = linop(ml.ml_mpower(diffOp, 2))
    A = ml.ml_dispatch('addbc', A, ml.ml_get(ev, ml.ml_neg(1)))
    A = ml.ml_dispatch('addbc', A, ml.ml_get(ev, 1))
    B = linop(ml.ml_mtimes(1j, diffOp))
    e_true = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(3), ml.ml_neg(2), ml.ml_neg(1), 1, 2, 3))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 6, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.diag(D), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 1, 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 2)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 6, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.diag(D), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 1, 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 4)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 6, 0, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.diag(D), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 1, 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(BV, D))), 1, 6)
    A = linop(ml.ml_mpower(diffOp, 2))
    B = linop(ml.ml_mtimes(1j, diffOp))
    B = ml.ml_dispatch('addbc', B, ml.ml_get(ev, ml.ml_neg(1)))
    B = ml.ml_dispatch('addbc', B, ml.ml_get(ev, 1))
    e_true = ml.ml_transpose(ml.ml_colon(1, 6))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, B, A, 6, 1, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.ml_rdivide(1, ml.diag(D)), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 2, 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(BV, ml.ml_mtimes(AV, D))), 2, 2)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, B, A, 6, 1, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.ml_rdivide(1, ml.diag(D)), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 2, 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(BV, ml.ml_mtimes(AV, D))), 2, 4)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, B, A, 6, 1, pref)
    V = _out_0
    D = _out_1
    e = ml.ml_mrdivide(ml.ml_rdivide(1, ml.diag(D)), ml.pi)
    er = ml.sort(ml.real(e))
    AV = ml.ml_mtimes(A, V)
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.ml_add(ml.norm(ml.ml_sub(er, e_true)), ml.norm(ml.imag(e))), 2, 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(BV, ml.ml_mtimes(AV, D))), 2, 6)
    tolVals = ml.repmat(6e-9, 2, 1)
    tolFuns = ml.repmat(4e-7, 2, 1)
    tol = ml.repmat(ml.ml_horzcat(tolVals, tolFuns), 1, 3)
    pass_ = ml.ml_lt(err, tol)
    return pass_

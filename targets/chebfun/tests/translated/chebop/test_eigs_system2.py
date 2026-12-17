"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_system2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_system2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    lamCorrect = ml.ml_vertcat(0, ml.ml_add(ml.ml_neg(0.5), ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(3), 2), 1j)), ml.ml_sub(ml.ml_neg(0.5), ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(3), 2), 1j)), ml.ml_add(ml.ml_neg(0.5), ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(15), 2), 1j)), ml.ml_sub(ml.ml_neg(0.5), ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(15), 2), 1j)))
    d = ml.ml_horzcat(0, ml.pi)
    A = chebop((lambda x, u: ml.ml_vertcat(ml.ml_add(ml.ml_neg(ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 2))), ml.diff(ml.ml_cell_get(u, 1)))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_cell_get(u, 1)))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.ml_cell_get(u, 1)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, 5, pref)
    V = _out_0
    D = _out_1
    lam = ml.diag(D)
    lam = ml.abs(lam)
    lamCorrect = ml.abs(lamCorrect)
    AV = ml.ml_empty()
    for vCounter in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
        AV = ml.ml_horzcat(AV, ml.ml_get(A, ml.ml_get(V, ml.ML_COLON, vCounter)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(lam, lamCorrect), ml.inf), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(V, D))), 2)
    A = ml.ml_setfield(A, 'domain', ml.ml_horzcat(0, ml.ml_mrdivide(ml.pi, 2), ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, 5, pref)
    V = _out_0
    D = _out_1
    lam_pw = ml.diag(D)
    lam_pw = ml.abs(lam_pw)
    AV = ml.ml_empty()
    for vCounter in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
        AV = ml.ml_horzcat(AV, ml.ml_get(A, ml.ml_get(V, ml.ML_COLON, vCounter)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(lam_pw, lamCorrect), ml.inf), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(V, D))), 4)
    d = ml.ml_horzcat(0, ml.pi)
    A = chebop((lambda u: ml.ml_vertcat(ml.ml_add(ml.ml_neg(ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 2))), ml.diff(ml.ml_cell_get(u, 1)))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_cell_get(u, 1)))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.ml_cell_get(u, 1)))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, 5, pref)
    V = _out_0
    D = _out_1
    lam = ml.diag(D)
    lam = ml.abs(lam)
    lamCorrect = ml.abs(lamCorrect)
    AV = ml.ml_empty()
    for vCounter in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
        AV = ml.ml_horzcat(AV, ml.ml_get(A, ml.ml_get(V, ml.ML_COLON, vCounter)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(lam, lamCorrect), ml.inf), 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(AV, ml.ml_mtimes(V, D))), 6)
    pass_ = ml.ml_lt(err, 1e-9)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_discretization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_discretization() -> Any:
    pass_ = ml.ml_empty()
    P55 = ml.ml_empty()
    err = ml.ml_empty()
    pref = ml.ml_empty()
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    dom = ml.ml_horzcat(ml.ml_neg(2), 2)
    I = chebmatrix(operatorBlock.eye(dom))
    D = chebmatrix(operatorBlock.diff(dom))
    u = chebfun('x.^2', dom)
    U = chebmatrix(operatorBlock.mult(u))
    D55 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(2.750000000000000), 3.414213562373094, ml.ml_neg(1.000000000000000), 0.585786437626905, ml.ml_neg(0.250000000000000)), ml.ml_horzcat(ml.ml_neg(0.853553390593274), 0.353553390593274, 0.707106781186548, ml.ml_neg(0.353553390593274), 0.146446609406726), ml.ml_horzcat(0.250000000000000, ml.ml_neg(0.707106781186548), 0, 0.707106781186548, ml.ml_neg(0.250000000000000)), ml.ml_horzcat(ml.ml_neg(0.146446609406726), 0.353553390593274, ml.ml_neg(0.707106781186548), ml.ml_neg(0.353553390593274), 0.853553390593274), ml.ml_horzcat(0.250000000000000, ml.ml_neg(0.585786437626905), 1.000000000000000, ml.ml_neg(3.414213562373094), 2.750000000000000))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', I, 5, pref), ml.eye(5))), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D, 5, pref), D55)), 2)
    xx = chebpts(5, dom)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', U, 5, pref), ml.diag(ml.ml_get(u, xx)))), 3)
    dom = ml.ml_horzcat(ml.ml_neg(2), 1, 1.5, 2)
    I = chebmatrix(operatorBlock.eye(dom))
    u = chebfun('x.^2', dom)
    U = chebmatrix(operatorBlock.mult(u))
    n = ml.ml_horzcat(5, 5, 5)
    x = chebpts(n, dom, 2)
    y = chebpts(n, dom, 1)
    P55 = ml.cell(3, 1)
    for k in ml.ml_iter(ml.ml_colon(1, 3)):
        idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), 5), ml.ml_colon(1, 5))
        P55 = ml.ml_cell_set(P55, barymat(ml.ml_get(y, idx), ml.ml_get(x, idx)), k)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', I, n, pref), ml.eye(ml.sum(n)))), 4)
    xx = chebpts(n, dom)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', U, n, pref), ml.diag(ml.ml_get(u, xx)))), 5)
    pass_ = ml.ml_lt(err, 1e-9)
    return pass_

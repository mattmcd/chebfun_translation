"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_chebmatrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebmatrix() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    pref = ml.ml_empty()
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    dom = ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(0.5), 1, 2)
    I = operatorBlock.eye(dom)
    D = operatorBlock.diff(dom)
    Z = operatorBlock.zeros(dom)
    x = chebfun('x', dom)
    u = ml.sin(ml.ml_power(x, 2))
    U = operatorBlock.mult(u)
    D5 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(5.499999999999999), 6.828427124746189, ml.ml_neg(2.000000000000000), 1.171572875253810, ml.ml_neg(0.500000000000000)), ml.ml_horzcat(ml.ml_neg(1.707106781186547), 0.707106781186547, 1.414213562373095, ml.ml_neg(0.707106781186548), 0.292893218813452), ml.ml_horzcat(0.500000000000000, ml.ml_neg(1.414213562373095), 0, 1.414213562373095, ml.ml_neg(0.500000000000000)), ml.ml_horzcat(ml.ml_neg(0.292893218813452), 0.707106781186548, ml.ml_neg(1.414213562373095), ml.ml_neg(0.707106781186547), 1.707106781186547), ml.ml_horzcat(0.500000000000000, ml.ml_neg(1.171572875253810), 2.000000000000000, ml.ml_neg(6.828427124746189), 5.499999999999999))
    A = ml.ml_vertcat(ml.ml_horzcat(I, Z), ml.ml_horzcat(D, U))
    M = ml.ml_dispatch('matrix', A, ml.ml_horzcat(5, 5, 5), pref)
    DD = ml.blkdiag(ml.ml_mtimes(ml.ml_mrdivide(2, 1.5), D5), ml.ml_mtimes(ml.ml_mrdivide(2, 1.5), D5), ml.ml_mtimes(ml.ml_mrdivide(2, 1), D5))
    _out_0, _out_1 = ml.ml_call_nargout(2, chebpts, ml.ml_horzcat(5, 5, 5), dom)
    xx = _out_0
    ww = _out_1
    UU = ml.diag(ml.ml_get(u, xx))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(M, ml.ml_vertcat(ml.ml_horzcat(ml.eye(15), ml.zeros(15)), ml.ml_horzcat(DD, UU)))), 1)
    A = ml.ml_vertcat(ml.ml_horzcat(I, x, ml.ml_mtimes(ml.ml_neg(3), I)), ml.ml_horzcat(functionalBlock.sum(dom), 5, functionalBlock.feval(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), dom)), ml.ml_horzcat(D, chebfun(1, dom), U))
    M = ml.ml_dispatch('matrix', A, ml.ml_horzcat(5, 5, 5), pref)
    MM = ml.ml_vertcat(ml.ml_horzcat(ml.eye(15), xx, ml.ml_mtimes(ml.ml_neg(3), ml.eye(15))), ml.ml_horzcat(ww, 5, ml.ml_horzcat(ml.zeros(1, 14), 1)), ml.ml_horzcat(DD, ml.ones(15, 1), UU))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(M, MM)), 2)
    v = ml.ml_vertcat(ml.exp(x), ml.pi, ml.cos(x))
    Av = ml.ml_mtimes(A, v)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_cell_get(v, 1), ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(3, ml.ml_cell_get(v, 3))), ml.ml_cell_get(Av, 1))), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.sum(ml.ml_cell_get(v, 1)), ml.ml_mtimes(5, ml.ml_cell_get(v, 2))), ml.feval(ml.ml_cell_get(v, 3), ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), ml.ml_cell_get(Av, 2))), 4)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(v, 1)), ml.pi), ml.ml_times(u, ml.ml_cell_get(v, 3))), ml.ml_cell_get(Av, 3))), 5)
    pass_ = ml.ml_lt(err, 1e-14)
    return pass_

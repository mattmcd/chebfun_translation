"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_linearsystems.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearsystems() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    tol = 1e-8
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    I = operatorBlock.eye(dom)
    D = operatorBlock.diff(dom)
    Z = operatorBlock.zeros(dom)
    x = chebfun('x', dom)
    c = ml.sin(ml.ml_power(x, 2))
    C = operatorBlock.mult(c)
    E = functionalBlock.eval(dom)
    El = ml.ml_get(E, ml.ml_get(dom, 1))
    Er = ml.ml_get(E, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    L = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), ml.ml_neg(I), ml.sin(x)), ml.ml_horzcat(C, D, chebfun(0, dom)), ml.ml_horzcat(functionalBlock.zero(dom), El, 4))
    f = ml.ml_vertcat(ml.ml_sub(x, 1), chebfun(0, dom), 1)
    B1 = ml.ml_horzcat(El, ml.ml_neg(Er), 0)
    B2 = ml.ml_horzcat(functionalBlock.sum(dom), El, 0)
    B3 = ml.ml_horzcat(ml.ml_mtimes(Er, D), functionalBlock.zero(dom), 0)
    B4 = ml.ml_horzcat(Er, ml.ml_neg(El), 2)
    L = ml.ml_dispatch('addbc', L, B1, 0)
    L = ml.ml_dispatch('addbc', L, B2, 1)
    L = ml.ml_dispatch('addbc', L, B3, 0)
    type = ml.ml_cell((chebcolloc2, ultraS, chebcolloc1, chebcolloc2, ultraS, chebcolloc1))
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'bvpTol', 1e-13)
    for k in ml.ml_iter(ml.ml_colon(1, 6)):
        prefs = ml.ml_setfield(prefs, 'discretization', ml.ml_cell_get(type, k))
        w = ml.linsolve(L, f, prefs)
        w1 = ml.ml_cell_get(w, 1)
        w2 = ml.ml_cell_get(w, 2)
        w3 = ml.ml_cell_get(w, 3)
        f1 = ml.ml_cell_get(f, 1)
        f2 = ml.ml_cell_get(f, 2)
        f3 = ml.ml_cell_get(f, 3)
        residual1 = ml.ml_sub(ml.ml_add(ml.ml_sub(ml.diff(w1, 2), w2), ml.ml_times(ml.sin(x), w3)), f1)
        err = ml.ml_set(err, ml.norm(residual1), k, 1)
        residual2 = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_times(c, w1), ml.diff(w2)), 0), f2)
        err = ml.ml_set(err, ml.norm(residual2), k, 2)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_add(ml.ml_add(0, ml.feval(w2, ml.ml_get(dom, 1))), ml.ml_mtimes(4, w3)), f3)), k, 3)
        v = ml.ml_cell_get(w, 2)
        u = ml.ml_cell_get(w, 1)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(v, ml.ml_get(dom, 2)))), k, 4)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_add(ml.sum(u), ml.ml_get(v, ml.ml_get(dom, 1))), 1)), k, 5)
        err = ml.ml_set(err, ml.abs(ml.feval(ml.diff(u), ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), k, 6)
        Du = ml.ml_mtimes(D, u)
        Dv = ml.ml_mtimes(D, v)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(u, 1, 'left'), ml.feval(u, 1, 'right')), k, 7)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(v, 1, 'left'), ml.feval(v, 1, 'right')), k, 8)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(Du, 1, 'left'), ml.feval(Du, 1, 'right')), k, 9)
        if ml.ml_bool(ml.ml_eq(k, 2)):
            f = ml.ml_vertcat(ml.abs(ml.ml_sub(x, 1)), ml.ml_mtimes(0, x), 1)
    pass_ = ml.ml_lt(err, tol)
    return pass_

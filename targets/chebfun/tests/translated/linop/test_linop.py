"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_linop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linop() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(2), 2)
    I = operatorBlock.eye(dom)
    D = operatorBlock.diff(dom)
    x = chebfun('x', dom)
    L = ml.ml_vertcat(ml.ml_horzcat(D, ml.ml_neg(I)), ml.ml_horzcat(I, D))
    f = ml.ml_vertcat(x, ml.ml_mtimes(0, x))
    E = functionalBlock.eval(dom)
    El = ml.ml_get(E, ml.ml_get(dom, 1))
    Er = ml.ml_get(E, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    B1 = ml.ml_horzcat(El, ml.ml_neg(Er))
    B2 = ml.ml_horzcat(functionalBlock.sum(dom), El)
    L = ml.ml_dispatch('addbc', L, B1, 0)
    L = ml.ml_dispatch('addbc', L, B2, 1)
    types = ml.ml_cell((chebcolloc2, ultraS))
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'bvpTol', 1e-13)
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        prefs = ml.ml_setfield(prefs, 'discretization', ml.ml_cell_get(types, k))
        u = ml.linsolve(L, f, prefs)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 2)), ml.ml_cell_get(f, 1))), k, 1)
        err = ml.ml_set(err, ml.norm(ml.ml_add(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 2)))), k, 2)
        v = ml.ml_cell_get(u, 2)
        u = ml.ml_cell_get(u, 1)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_neg(2)), ml.ml_get(v, 2))), k, 3)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_add(ml.sum(u), ml.ml_get(v, ml.ml_neg(2))), 1)), k, 4)
    err
    pass_ = ml.ml_lt(err, 1e-9)
    return pass_

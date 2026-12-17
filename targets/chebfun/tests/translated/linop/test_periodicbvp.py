"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_periodicbvp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_periodicbvp() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    tol = 1e-8
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, dom)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, dom)
    z = _out_0
    E = _out_1
    s = _out_2
    x = chebfun('x', dom)
    c = ml.sin(ml.ml_power(x, 2))
    C = operatorBlock.mult(c)
    El = ml.ml_get(E, ml.ml_get(dom, 1))
    Er = ml.ml_get(E, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    L = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), ml.ml_neg(I), ml.sin(x)), ml.ml_horzcat(C, D, chebfun(0, dom)), ml.ml_horzcat(functionalBlock.zero(dom), El, 4))
    f = ml.ml_vertcat(ml.sin(x), chebfun(0, dom), 1)
    L = ml.ml_dispatch('addbc', L, 'periodic')
    type = ml.ml_cell((chebcolloc2, chebcolloc1, ultraS, chebcolloc2, chebcolloc1, ultraS))
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'bvpTol', 1e-14)
    w = ml.ml_empty()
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
        Du = ml.ml_mtimes(D, u)
        Dv = ml.ml_mtimes(D, v)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.pi), ml.ml_get(u, ml.ml_neg(ml.pi)))), k, 4)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(v, ml.pi), ml.ml_get(v, ml.ml_neg(ml.pi)))), k, 5)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(Du, ml.pi), ml.ml_get(Du, ml.ml_neg(ml.pi)))), k, 6)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(u, ml.ml_mrdivide(ml.pi, 2), 'left'), ml.feval(u, ml.ml_mrdivide(ml.pi, 2), 'right')), k, 7)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(v, ml.ml_mrdivide(ml.pi, 2), 'left'), ml.feval(v, ml.ml_mrdivide(ml.pi, 2), 'right')), k, 8)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(Du, ml.ml_mrdivide(ml.pi, 2), 'left'), ml.feval(Du, ml.ml_mrdivide(ml.pi, 2), 'right')), k, 9)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(u, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'left'), ml.feval(u, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'right')), k, 10)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(v, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'left'), ml.feval(v, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'right')), k, 11)
        err = ml.ml_set(err, ml.ml_sub(ml.feval(Du, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'left'), ml.feval(Du, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 'right')), k, 12)
        if ml.ml_bool(ml.ml_eq(k, 2)):
            f = ml.ml_vertcat(ml.abs(ml.cos(x)), ml.ml_mtimes(0, x), 1)
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    D = operatorBlock.diff(dom)
    D2 = operatorBlock.diff(dom, 2)
    a1 = chebfun((lambda x: ml.ml_add(1, ml.sin(ml.ml_mtimes(2, x)))), dom)
    A1 = operatorBlock.mult(a1)
    a0 = chebfun((lambda x: ml.ml_add(1, ml.cos(x))), dom)
    A0 = operatorBlock.mult(a0)
    L = linop(ml.ml_add(ml.ml_add(D2, ml.ml_mtimes(A1, D)), A0))
    f = chebfun((lambda x: ml.cos(x)), dom)
    prefs = ml.ml_setfield(prefs, 'discretization', trigcolloc)
    u = ml.linsolve(L, f, prefs)
    u = ml.ml_cell_get(u, 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_times(a1, ml.diff(u))), ml.ml_times(a0, u)), f)), 1, 13)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_mtimes(2, ml.pi)), ml.ml_get(u, 0))), 2, 13)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_mtimes(2, ml.pi)), ml.feval(ml.diff(u), 0))), 3, 13)
    pass_ = ml.ml_lt(err, tol)
    return pass_

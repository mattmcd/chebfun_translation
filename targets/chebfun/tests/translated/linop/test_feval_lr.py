"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_feval_lr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval_lr() -> Any:
    pass_ = ml.ml_empty()
    Bl = ml.ml_empty()
    Br = ml.ml_empty()
    err = ml.ml_empty()
    tol = 1e-12
    d = ml.ml_horzcat(ml.ml_neg(1), 0, 1)
    x = chebfun((lambda x: x), d)
    s = ml.ml_add(ml.ml_times(ml.cos(ml.ml_add(x, ml.ml_mrdivide(ml.pi, 4))), ml.sign(x)), 0.5)
    L = functionalBlock.feval(0, d)
    Ll = functionalBlock.feval(0, d, 'left')
    Lr = functionalBlock.feval(0, d, 'right')
    cl = ml.ml_add(ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.pi, 4))), 0.5)
    cr = ml.ml_add(ml.cos(ml.ml_mrdivide(ml.pi, 4)), 0.5)
    c = ml.ml_mrdivide(ml.ml_add(cl, cr), 2)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(L, s), c)), 1)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(Ll, s), cl)), 2)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(Lr, s), cr)), 3)
    Bl = chebmatrix(Ll)
    Br = chebmatrix(Lr)
    Bl = ml.ml_setfield(Bl, 'domain', ml.ml_getfield(s, 'domain'))
    Br = ml.ml_setfield(Br, 'domain', ml.ml_getfield(s, 'domain'))
    Bs = chebmatrix(s)
    s = ml.ml_add(ml.ml_times(ml.cos(ml.ml_add(x, ml.ml_mrdivide(ml.pi, 4))), ml.abs(x)), 0.5)
    D = operatorBlock.diff(ml.ml_getfield(s, 'domain'))
    Al = ml.ml_mtimes(Ll, D)
    Ar = ml.ml_mtimes(Lr, D)
    cpl = ml.ml_mrdivide(ml.ml_neg(ml.sqrt(2)), 2)
    cpr = ml.ml_mrdivide(ml.sqrt(2), 2)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(Al, s), cpl)), 4)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(Ar, s), cpr)), 5)
    pass_ = ml.ml_lt(err, tol)
    return pass_

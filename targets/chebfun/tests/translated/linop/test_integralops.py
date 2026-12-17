"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_integralops.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integralops() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    tol = 1e-10
    method = ml.ml_cell((chebcolloc2, chebcolloc1))
    kind = ml.ml_horzcat(2, 1)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(kind))):
        d = ml.ml_horzcat(0, 1)
        x = chebfun((lambda x: x), d, 'chebkind', ml.ml_get(kind, k))
        prefs = cheboppref()
        prefs = ml.ml_setfield(prefs, 'discretization', ml.ml_cell_get(method, k))
        F = operatorBlock.fred((lambda x, y: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_sub(x, y)))), d)
        A = linop(ml.ml_add(operatorBlock.eye(d), F))
        u = chebmatrix(ml.ml_times(x, ml.exp(x)))
        f = ml.ml_mtimes(A, u)
        v = ml.linsolve(A, f, prefs)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(u, 1), ml.ml_cell_get(v, 1))), k, 1)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(kind))):
        d = ml.ml_horzcat(0, ml.pi)
        x = chebfun((lambda x: x), d, 'chebkind', ml.ml_get(kind, k))
        prefs = cheboppref()
        prefs = ml.ml_setfield(prefs, 'discretization', ml.ml_cell_get(method, k))
        V = operatorBlock.volt((lambda x, y: ml.ml_times(x, y)), d)
        f = chebmatrix(ml.ml_add(ml.ml_times(ml.ml_power(x, 2), ml.cos(x)), ml.ml_times(ml.ml_sub(1, x), ml.sin(x))))
        A = linop(ml.ml_sub(operatorBlock.eye(d), V))
        u = ml.linsolve(A, f, prefs)
        Au = ml.ml_mtimes(A, u)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(u, 1), ml.sin(x))), k, 2)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Au, 1), ml.ml_cell_get(f, 1))), k, 3)
    pass_ = ml.ml_lt(ml.ml_transpose(ml.ml_get(err, ml.ML_COLON)), tol)
    return pass_

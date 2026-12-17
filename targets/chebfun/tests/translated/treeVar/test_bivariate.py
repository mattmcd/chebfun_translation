"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/treeVar/test_bivariate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bivariate(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    errors = ml.ml_empty()
    dom = ml.ml_horzcat(0, 2)
    rhs = 3.2
    alp = 2
    tArg = 1
    uArg = ml.ml_horzcat(0.4, 0.2)
    sArg = 2
    testMethods = ml.ml_cell((ml.ml_sub, ml.ml_add, ml.ml_power, ml.ml_rdivide, ml.ml_times, ml.ml_mrdivide, ml.ml_mtimes))
    errors = ml.zeros(ml.length(testMethods), 1)
    for mCounter in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(testMethods), 2))):
        method = ml.ml_cell_get(testMethods, mCounter)
        myFun = (lambda alp=alp, method=method: (lambda u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.diff(u)), ml.ml_mtimes(alp, ml.ml_get(method, u, ml.diff(u))))))()
        anonFun = treeVar.toFirstOrder(myFun, rhs, dom)
        correctFun = (lambda alp=alp, method=method, rhs=rhs: (lambda t, u: ml.ml_vertcat(ml.ml_get(u, 2), ml.ml_sub(ml.ml_sub(rhs, ml.ml_get(u, 2)), ml.ml_mtimes(alp, ml.ml_get(method, ml.ml_get(u, 1), ml.ml_get(u, 2)))))))()
        errors = ml.ml_set(errors, ml.norm(ml.ml_sub(ml.ml_get(anonFun, tArg, uArg), ml.ml_get(correctFun, tArg, uArg))), mCounter)
    for mCounter in ml.ml_iter(ml.ml_colon(ml.ml_sub(ml.length(testMethods), 1), ml.length(testMethods))):
        method = ml.ml_cell_get(testMethods, mCounter)
        myFun = (lambda alp=alp, method=method, sArg=sArg: (lambda u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.diff(u)), ml.ml_mtimes(alp, ml.ml_get(method, u, sArg)))))()
        anonFun = treeVar.toFirstOrder(myFun, rhs, dom)
        correctFun = (lambda alp=alp, method=method, rhs=rhs, sArg=sArg: (lambda t, u: ml.ml_vertcat(ml.ml_get(u, 2), ml.ml_sub(ml.ml_sub(rhs, ml.ml_get(u, 2)), ml.ml_mtimes(alp, ml.ml_get(method, ml.ml_get(u, 1), sArg))))))()
        errors = ml.ml_set(errors, ml.norm(ml.ml_sub(ml.ml_get(anonFun, tArg, uArg), ml.ml_get(correctFun, tArg, uArg))), mCounter)
    pass_ = ml.ml_lt(errors, ml.ml_mtimes(10, ml.eps))
    return pass_

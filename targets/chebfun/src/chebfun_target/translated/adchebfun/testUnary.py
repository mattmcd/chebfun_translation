"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/testUnary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def testUnary(funcList: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (funcList, tol) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        tol = 1e-2
    pass_ = ml.zeros(3, ml.numel(funcList))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(funcList))):
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTesting, ml.ml_cell_get(funcList, k))
        err = _out_0
        lin = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(err), ml.ml_mtimes(50, ml.eps)), 1, k)
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.taylorTesting, ml.ml_cell_get(funcList, k))
        order1 = _out_0
        order2 = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tol), ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order2, 2))), tol)), 2, k)
        pass_ = ml.ml_set_cow(pass_, ml.ml_eq(lin, 0), 3, k)
    return pass_

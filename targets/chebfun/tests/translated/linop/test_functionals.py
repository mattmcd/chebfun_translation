"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_functionals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_functionals() -> Any:
    pass_ = ml.ml_empty()
    d = ml.ml_horzcat(ml.ml_neg(1), 2)
    x = chebfun((lambda x: x), d)
    f = ml.ml_rdivide(ml.cos(x), ml.ml_add(1, ml.ml_power(x, 2)))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals, d)
    z = _out_0
    e = _out_1
    s = _out_2
    dt = _out_3
    A = ml.ml_vertcat(ml.ml_sub(s, z), ml.ml_mtimes(ml.ml_neg(2), ml.ml_get(dt, ml.ml_power(x, 2))))
    Af = ml.ml_mtimes(A, chebmatrix(f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), ml.ml_get(Af, 1))), ml.ml_mtimes(100, ml.eps)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(2), ml.ml_mtimes(ml.ml_ctranspose(f), ml.ml_power(x, 2))), ml.ml_get(Af, 2))), ml.ml_mtimes(100, ml.eps)), 2)
    A = ml.ml_vertcat(ml.ml_get(e, 2), ml.ml_get(e, 0))
    Af = ml.ml_mtimes(A, chebmatrix(f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 2), ml.ml_get(Af, 1))), ml.ml_mtimes(100, ml.eps)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0), ml.ml_get(Af, 2))), ml.ml_mtimes(100, ml.eps)), 4)
    return pass_

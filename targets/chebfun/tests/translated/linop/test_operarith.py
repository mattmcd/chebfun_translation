"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_operarith.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_operarith() -> Any:
    pass_ = ml.ml_empty()
    d = ml.ml_horzcat(ml.ml_neg(1), 4)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    M = _out_4
    f = chebfun((lambda x: ml.exp(ml.ml_add(ml.ml_power(ml.sin(x), 2), 2))), d)
    F = ml.ml_get(M, f)
    A = ml.ml_neg(ml.ml_add(ml.ml_sub(ml.ml_mtimes(2, ml.ml_mpower(D, 2)), ml.ml_mtimes(F, C)), ml.ml_mtimes(3, I)))
    Af = ml.ml_mtimes(A, f)
    pass_ = ml.ml_lt(ml.norm(ml.ml_sub(Af, ml.ml_sub(ml.ml_sub(ml.ml_times(f, ml.cumsum(f)), ml.ml_mtimes(2, ml.diff(f, 2))), ml.ml_mtimes(3, f)))), ml.ml_mtimes(1e4, ml.eps))
    return pass_

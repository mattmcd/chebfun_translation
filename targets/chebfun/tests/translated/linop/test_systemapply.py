"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_systemapply.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_systemapply() -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-14
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    D = _out_2
    x = chebfun('x', d)
    A = ml.ml_vertcat(ml.ml_horzcat(ml.ml_add(I, ml.ml_mtimes(2, ml.ml_mpower(D, 2))), ml.ml_neg(D)), ml.ml_horzcat(D, Z))
    B = ml.ml_mpower(A, 2)
    u = ml.ml_vertcat(ml.sin(x), ml.exp(x))
    v = ml.ml_mtimes(A, u)
    w = ml.ml_mtimes(A, v)
    z = ml.ml_mtimes(ml.ml_add(B, ml.ml_mtimes(3, ml.ml_dispatch('identity', B))), u)
    u1 = ml.ml_cell_get(u, 1)
    u2 = ml.ml_cell_get(u, 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(v, 1), ml.ml_sub(ml.ml_add(u1, ml.ml_mtimes(2, ml.diff(u1, 2))), ml.diff(u2)))), ml.ml_mtimes(50, tol)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(v, 2), ml.diff(u1))), ml.ml_mtimes(2, tol)), 2)
    r = ml.ml_sub(w, ml.ml_mtimes(B, u))
    pass_ = ml.ml_vertcat(ml.ml_get(pass_, ml.ML_COLON), ml.ml_lt(ml.cellfun(ml.norm, ml.ml_getfield(r, 'blocks')), ml.ml_mtimes(1e-10, ml.ml_mrdivide(tol, ml.eps))))
    r = ml.ml_sub(ml.ml_sub(z, w), ml.ml_mtimes(3, u))
    pass_ = ml.ml_vertcat(ml.ml_get(pass_, ml.ML_COLON), ml.ml_lt(ml.cellfun(ml.norm, ml.ml_getfield(r, 'blocks')), ml.ml_mtimes(1e-10, ml.ml_mrdivide(tol, ml.eps))))
    return pass_

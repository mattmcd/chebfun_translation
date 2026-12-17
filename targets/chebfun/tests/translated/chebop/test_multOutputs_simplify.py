"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_multOutputs_simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_multOutputs_simplify(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    L = chebop((lambda t, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), u), ml.ml_add(ml.diff(v, 2), ml.ml_mtimes(100, v)))), ml.ml_horzcat(0, 10))
    L = ml.ml_setfield(L, 'lbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(u), ml.ml_sub(v, 1), ml.diff(v))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, L, 0)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_ne(ml.length(u), ml.length(v)), 1)
    uv = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(ml.ml_cell_get(uv, 1)), ml.length(ml.ml_cell_get(uv, 2))), 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, uv)
    u2 = _out_0
    v2 = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(u), ml.length(u2))) and ml.ml_bool(ml.ml_eq(ml.length(v), ml.length(v2)))), 3)
    return pass_

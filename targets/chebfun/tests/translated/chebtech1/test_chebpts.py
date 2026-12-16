"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech1/test_chebpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpts(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.eps)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, 0)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(x)) and ml.ml_bool(ml.isempty(w)))) and ml.ml_bool(ml.isempty(v))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, 1)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(x, 0)) and ml.ml_bool(ml.ml_eq(w, 2)))) and ml.ml_bool(ml.ml_eq(v, 1))), 2)
    x = chebtech1.chebpts(2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(2, 1)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)))), ml.inf), tol))), 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebtech1.chebpts, 2)
    ignored = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, 2)))) and ml.ml_bool(ml.all(ml.ml_eq(w, ml.ml_horzcat(1, 1))))), 4)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, 2)
    ignored1 = _out_0
    ignored2 = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(2, 1)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)))), ml.inf), tol))), 5)
    x = chebtech1.chebpts(3)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(3, 1)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(ml.sqrt(3)), 2), 0, ml.ml_mrdivide(ml.sqrt(3), 2))), ml.inf), tol))), 6)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebtech1.chebpts, 3)
    ignored = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, 3)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(w, ml.ml_horzcat(ml.ml_mrdivide(4, 9), ml.ml_mrdivide(10, 9), ml.ml_mrdivide(4, 9))), ml.inf), tol))), 7)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, 3)
    ignored1 = _out_0
    ignored2 = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(3, 1)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_vertcat(0.5, ml.ml_neg(1), 0.5)), ml.inf), tol))), 8)
    n = 129
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_horzcat(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)), ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)), ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1)))), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(x, ml.ml_colon(1, ml.ml_mrdivide(ml.ml_sub(n, 1), 2))), ml.ml_get(x, ml.ml_colon(n, ml.ml_mrdivide(ml.ml_add(n, 3), 2), ml.ml_neg(1)))), ml.inf), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(x, ml.ml_mrdivide(ml.ml_add(n, 1), 2)), tol), 11)
    return pass_

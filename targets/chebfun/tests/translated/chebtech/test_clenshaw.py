"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_clenshaw.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_clenshaw(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.eps)
    c = ml.sqrt(2)
    v = chebtech.clenshaw(0, c)
    pass_ = ml.ml_set(pass_, ml.ml_eq(c, v), 1)
    x = ml.ml_vertcat(ml.ml_neg(0.5), 1)
    v = chebtech.clenshaw(x, c)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(2, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(c, v)))), 2)
    c = ml.ml_horzcat(c, c, c)
    v = chebtech.clenshaw(x, c)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(2, 3)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.repmat(c, 2, 1), v)), 0))), 3)
    c = ml.ml_transpose(ml.ml_colon(5, 1, ml.ml_neg(1)))
    x = ml.ml_vertcat(ml.ml_neg(0.5), ml.ml_neg(0.1), 1)
    v = chebtech.clenshaw(x, c)
    vTrue = ml.ml_vertcat(3, 3.1728, 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 4)
    vTrue2 = ml.ml_vertcat(0, 3.6480, 15)
    v = chebtech.clenshaw(x, ml.ml_horzcat(c, ml.ml_get(c, ml.ml_colon(ml.ml_end(c, 0, 1), 1, ml.ml_neg(1)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_horzcat(vTrue, vTrue2)), ml.inf), tol), 5)
    return pass_

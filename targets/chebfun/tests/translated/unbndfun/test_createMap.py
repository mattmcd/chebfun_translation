"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_createMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_createMap(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e1, ml.eps)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    map = unbndfun.createMap(dom)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'For', False), ml.ml_horzcat(ml.ml_neg(1), 1)), ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.ml_sub(ml.ml_get(ml.ml_getfield(map, 'Inv', False), ml.ml_horzcat(ml.ml_neg(1e100), 1e100)), ml.ml_horzcat(ml.ml_neg(1), 1)), tol)))), 1)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), 3)
    map = unbndfun.createMap(dom)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'For', False), ml.ml_horzcat(ml.ml_neg(1), 1)), ml.ml_horzcat(ml.ml_neg(ml.Inf), 3)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'Inv', False), ml.ml_horzcat(ml.ml_neg(1e100), 3)), ml.ml_horzcat(ml.ml_neg(1), 1))))), 2)
    dom = ml.ml_horzcat(ml.ml_neg(100), ml.Inf)
    map = unbndfun.createMap(dom)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'For', False), ml.ml_horzcat(ml.ml_neg(1), 1)), ml.ml_horzcat(ml.ml_neg(100), ml.Inf)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'Inv', False), ml.ml_horzcat(ml.ml_neg(100), 1e100)), ml.ml_horzcat(ml.ml_neg(1), 1))))), 3)
    return pass_

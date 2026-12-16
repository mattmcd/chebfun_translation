"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_createMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_createMap(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    map = bndfun.createMap(dom)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'For', False), ml.ml_horzcat(ml.ml_neg(1), 1)), dom))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'Inv', False), dom), ml.ml_horzcat(ml.ml_neg(1), 1))))), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(ml.ml_getfield(map, 'Der', False), 1), ml.ml_mrdivide(ml.diff(dom), 2)), 2)
    return pass_

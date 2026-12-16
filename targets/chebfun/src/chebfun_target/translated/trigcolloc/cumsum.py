"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(disc: Any = _UNSET, m: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    dom = ml.ml_getfield(disc, 'domain')
    n = ml.ml_getfield(disc, 'dimension')
    if ml.ml_bool(ml.ml_eq(m, 0)):
        C = ml.eye(ml.sum(n))
    else:
        rescaleFactor = ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))
        C = ml.ml_mtimes(trigcolloc.cumsummat(n), ml.ml_mrdivide(rescaleFactor, ml.ml_mtimes(2, ml.pi)))
        C = ml.ml_mpower(C, m)
    return C

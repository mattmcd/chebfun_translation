"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/toFunctionIn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionIn(disc: Any = _UNSET, values: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.ml_getfield(disc, 'numIntervals'), 1)):
        values = ml.mat2cell(values, ml.ml_getfield(disc, 'dimension'))
    else:
        values = ml.ml_cell((values,))
    f = chebfun(values, ml.ml_getfield(disc, 'domain'), 'chebkind', 2)
    return f

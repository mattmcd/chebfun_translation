"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(disc: Any = _UNSET, y: Any = _UNSET) -> Any:
    E = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'functionPoints', disc)
    x = _out_0
    v = _out_2
    offset = ml.cumsum(ml.ml_vertcat(0, ml.ml_get(n, ml.ML_COLON)))
    N = ml.ml_get(offset, ml.ml_end(offset, 0, 1))
    E = ml.zeros(1, N)
    y = ml.ml_get(y, x)
    intnum = chebfun.whichInterval(ml.ml_getfield(disc, 'domain'), y)
    intnum = ml.max(intnum, 1)
    intnum = ml.min(intnum, ml.numel(n))
    for i in ml.ml_iter(ml.ml_ctranspose(ml.unique(intnum))):
        j = ml.ml_eq(i, intnum)
        active = ml.ml_add(ml.ml_get(offset, i), ml.ml_colon(1, ml.ml_get(n, i)))
        E = ml.ml_set_cow(E, barymat(ml.ml_get(y, j), ml.ml_get(x, active), ml.ml_get(v, active)), j, active)
    return E

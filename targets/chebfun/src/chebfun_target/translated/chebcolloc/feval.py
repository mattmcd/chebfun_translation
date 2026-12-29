"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(disc: Any = _UNSET, location: Any = _UNSET, direction: Any = _UNSET) -> Any:
    E = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'functionPoints', disc)
    x = _out_0
    ignored = _out_1
    v = _out_2
    offset = ml.cumsum(ml.ml_vertcat(0, ml.ml_get(n, ml.ML_COLON)))
    N = ml.ml_get(offset, ml.ml_end(offset, 0, 1))
    E = ml.zeros(1, N)
    intnum = disc.whichInterval(location, direction)
    active = ml.ml_add(ml.ml_get(offset, intnum), ml.ml_colon(1, ml.ml_get(n, intnum)))
    E = ml.ml_set_cow(E, barymat(location, ml.ml_get(x, active), ml.ml_get(v, active)), 1, active)
    return E

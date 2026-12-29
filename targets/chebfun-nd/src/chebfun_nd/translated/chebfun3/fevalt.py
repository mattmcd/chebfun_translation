"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/fevalt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fevalt(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, z: Any = _UNSET) -> Any:
    W = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        W = ml.ml_cell((ml.ml_empty(),))
        return W
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    colVals = ml.feval(fCols, ml.ml_get(x, ml.ML_COLON))
    rowVals = ml.feval(fRows, ml.ml_get(y, ml.ML_COLON))
    tubeVals = ml.feval(fTubes, ml.ml_get(z, ml.ML_COLON))
    W = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, colVals, 1), rowVals, 2), tubeVals, 3)
    return W

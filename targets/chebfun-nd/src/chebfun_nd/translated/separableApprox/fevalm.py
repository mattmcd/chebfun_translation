"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/fevalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fevalm(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    D = _out_1
    rows = _out_2
    zCol = ml.feval(cols, ml.ml_get(y, ml.ML_COLON))
    zRow = ml.feval(rows, ml.ml_get(x, ml.ML_COLON))
    out = ml.ml_mtimes(ml.ml_mtimes(zCol, D), ml.ml_transpose(zRow))
    return out

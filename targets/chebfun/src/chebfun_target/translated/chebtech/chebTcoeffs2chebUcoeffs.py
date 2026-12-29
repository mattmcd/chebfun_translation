"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/chebTcoeffs2chebUcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebTcoeffs2chebUcoeffs(cT: Any = _UNSET) -> Any:
    cU = ml.ml_empty()
    if ml.ml_bool(ml.isempty(cT)):
        cU = ml.ml_empty()
        return cU
    nCols = ml.size(cT, 2)
    cU = ml.ml_vertcat(cT, ml.zeros(2, nCols))
    cU = ml.ml_set_cow(cU, ml.ml_mtimes(2, ml.ml_get(cT, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    cU = ml.ml_mtimes(0.5, ml.ml_vertcat(ml.ml_sub(ml.ml_get(cU, ml.ml_colon(1, ml.ml_sub(ml.ml_end(cU, 0, 2), 2)), ml.ML_COLON), ml.ml_get(cU, ml.ml_colon(3, ml.ml_end(cU, 0, 2)), ml.ML_COLON)), ml.ml_get(cU, ml.ml_colon(ml.ml_sub(ml.ml_end(cU, 0, 2), 1), ml.ml_end(cU, 0, 2)), ml.ML_COLON)))
    cU = ml.ml_get(cU, ml.ml_colon(1, ml.ml_sub(ml.ml_end(cU, 0, 2), 2)), ml.ML_COLON)
    return cU

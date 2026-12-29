"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rank(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        r = ml.size(ml.ml_getfield(F, 'core'))
        if ml.ml_bool(ml.ml_lt(ml.numel(r), 3)):
            r = ml.ml_horzcat(r, 1)
        if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(ml.ml_getfield(F, 'core', False), ml.ML_COLON), 0))):
            r = ml.ml_horzcat(0, 0, 0)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.max(ml.ml_get(r, ml.ML_COLON)),))
        else:
            varargout = ml.ml_cell((ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)))
        return ml.ml_unpack_varargout(varargout, _nargout)

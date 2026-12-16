"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/quasi2cheb.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quasi2cheb(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        isArrayValued = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(ml.numel(F), 2)):
            isArrayValued = 1
            return ml.ml_return_n(_nargout, F, isArrayValued)
        F = ml.ml_dispatch('restrict', F, ml.get(F, 'domain'))
        F = ml.ml_dispatch('cheb2cell', F)
        F = ml.cat(ml.ml_sub(2, ml.ml_getfield(ml.ml_cell_get(F, 1), 'isTransposed')), *ml.ml_cell_expand(F))
        isArrayValued = ml.ml_eq(ml.numel(F), 1)
        return ml.ml_return_n(_nargout, F, isArrayValued)

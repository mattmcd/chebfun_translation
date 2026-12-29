"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        _nested_tmp = ml.ml_setfield(ml.ml_get(F, j), 'pointValues', ml.ml_neg(ml.ml_getfield(ml.ml_get(F, j), 'pointValues')))
        F = ml.ml_set_cow(F, _nested_tmp, j)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(ml.ml_get(F, j), 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_get(F, j), 'funs'), ml.ml_neg(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(F, j), 'funs', False), k)), k)
            _nested_tmp = ml.ml_setfield(ml.ml_get(F, j), 'funs', _nested_tmp)
            F = ml.ml_set_cow(F, _nested_tmp, j)
    return F

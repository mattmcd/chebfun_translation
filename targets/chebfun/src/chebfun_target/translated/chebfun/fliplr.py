"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/fliplr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fliplr(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(F), 1)) and ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed'))))):
        idx = ml.fliplr(ml.ml_colon(1, ml.ml_dispatch('numColumns', F)))
        F = ml.ml_get(F, idx)
    else:
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            F = ml.ml_set_cow(F, columnFliplr(ml.ml_get(F, k)), k)
    return F

def columnFliplr(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'isTransposed'))):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.fliplr(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
        f = ml.ml_setfield(f, 'pointValues', ml.fliplr(ml.ml_getfield(f, 'pointValues')))
    else:
        f = ml.ml_transpose(ml.flipud(ml.ml_transpose(f)))
    return f

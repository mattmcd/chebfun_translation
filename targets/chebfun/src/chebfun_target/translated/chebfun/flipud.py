"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(F), 1)) and ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')))):
        idx = ml.fliplr(ml.ml_colon(1, ml.ml_dispatch('numColumns', F)))
        F = ml.ml_get(F, idx)
    else:
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            F = ml.ml_set_cow(F, columnFlipud(ml.ml_get(F, k)), k)
    return F

def columnFlipud(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'isTransposed'))):
        newDomain = ml.ml_add(ml.ml_neg(ml.fliplr(ml.ml_getfield(f, 'domain'))), ml.sum(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))))
        f = ml.ml_setfield(f, 'pointValues', ml.flipud(ml.ml_getfield(f, 'pointValues')))
        f = ml.ml_setfield(f, 'funs', ml.ml_get(ml.ml_getfield(f, 'funs', False), ml.ml_colon(ml.ml_end(ml.ml_getfield(f, 'funs', False), 0, 1), 1, ml.ml_neg(1))))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.flipud(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_get(newDomain, ml.ml_colon(k, ml.ml_add(k, 1)))), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
        f = ml.ml_setfield(f, 'domain', newDomain)
    else:
        f = ml.ml_transpose(ml.fliplr(ml.ml_transpose(f)))
    return f

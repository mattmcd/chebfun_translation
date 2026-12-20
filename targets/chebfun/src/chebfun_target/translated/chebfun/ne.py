"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ne.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ne(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        h = f
        return h
    elif ml.ml_bool(ml.isempty(g)):
        h = g
        return h
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.min(ml.size(f)), 1)) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(g)), 1)))):
        ml.error('CHEBFUN:CHEBFUN:ne:array', '~= does not support array-valued CHEBFUN objects.')
    h = ml.sign(ml.ml_sub(f, g))
    vals = ml.get(h, 'rval-local')
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(h, 'funs')))):
        if ml.ml_bool(ml.ml_ne(ml.ml_get(vals, k), 0)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_add(1, ml.ml_mtimes(0, ml.ml_cell_get(ml.ml_getfield(h, 'funs', False), k))), k)
            h = ml.ml_setfield(h, 'funs', _nested_tmp)
    ind = ml.isnan(ml.ml_getfield(h, 'pointValues'))
    h = ml.ml_setfield(h, 'pointValues', ml.double(ml.logical(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ml.ml_not(ind)))))
    h = ml.ml_dispatch('merge', h)
    return h

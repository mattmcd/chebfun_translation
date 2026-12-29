"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/eq.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def eq(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        h = f
        return h
    elif ml.ml_bool(ml.isempty(g)):
        h = g
        return h
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.min(ml.size(f)), 1)) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(g)), 1)))):
        ml.error('CHEBFUN:CHEBFUN:eq:array', '== does not support array-valued CHEBFUN objects.')
    h = ml.sign(ml.ml_sub(f, g))
    vals = ml.get(h, 'rval-local')
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(h, 'funs')))):
        if ml.ml_bool(ml.ml_eq(ml.ml_get(vals, k), 0)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_add(1, ml.ml_mtimes(0, ml.ml_cell_get(ml.ml_getfield(h, 'funs', False), k))), k)
            h = ml.ml_setfield(h, 'funs', _nested_tmp)
        else:
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_mtimes(0, ml.ml_cell_get(ml.ml_getfield(h, 'funs', False), k)), k)
            h = ml.ml_setfield(h, 'funs', _nested_tmp)
    nanMask = ml.isnan(ml.ml_getfield(h, 'pointValues'))
    ind = ml.ml_not(nanMask)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(h, 'pointValues'), ml.ml_not(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind)), ind)
    h = ml.ml_setfield(h, 'pointValues', _nested_tmp)
    h = ml.ml_dispatch('merge', h)
    return h

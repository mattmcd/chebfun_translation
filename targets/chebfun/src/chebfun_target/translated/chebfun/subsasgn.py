"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/subsasgn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsasgn(f: Any = _UNSET, index: Any = _UNSET, val: Any = _UNSET) -> Any:
    idx = ml.ml_empty()
    idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
    _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
    if ml.ml_switch_match(_switch_val, '.'):
        f = ml.builtin('subsasgn', f, index, val)
    elif ml.ml_switch_match(_switch_val, '()'):
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')) and ml.ml_bool(ml.ml_ge(ml.numel(idx), 2)))):
            idx = ml.ml_set_cow(idx, ml.ml_get(idx, ml.ml_horzcat(2, 1)), ml.ml_colon(1, 2))
        if ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(idx, 1))) and ml.ml_bool(ml.strcmp(ml.ml_cell_get(idx, 1), ':')))):
            f = ml.ml_dispatch('assignColumns', f, ml.ml_cell_get(idx, 2), val)
        else:
            f = ml.ml_dispatch('definePoint', f, ml.ml_cell_get(idx, 1), val)
    elif ml.ml_switch_match(_switch_val, '{}'):
        f = ml.ml_dispatch('defineInterval', f, ml.ml_array(ml.ml_cell_get(idx, ml.ML_COLON)), val)
    else:
        ml.error('CHEBFUN:CHEBFUN:subsasgn:UnexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
    return f

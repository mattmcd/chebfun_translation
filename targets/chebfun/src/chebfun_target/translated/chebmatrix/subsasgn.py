"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/subsasgn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsasgn(A: Any = _UNSET, sa: Any = _UNSET, B: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    _switch_val = ml.ml_getfield(ml.ml_get(sa, 1), 'type')
    if ml.ml_bool(ml.ml_eq(_switch_val, '()')) or ml.ml_bool(ml.ml_eq(_switch_val, '{}')):
        if ml.ml_bool(ml.isa(B, 'chebmatrix')):
            data = ml.ml_getfield(B, 'blocks')
        elif ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_get(sa, 1), 'type'), '{}')):
            data = B
        else:
            data = ml.ml_cell((B,))
        A = ml.ml_setfield(A, 'blocks', ml.ml_dispatch('subsasgn', ml.ml_getfield(A, 'blocks'), sa, data))
    else:
        if ml.ml_bool(ml.ml_gt(ml.length(sa), 1)):
            p = ml.ml_getfield(A, str(ml.ml_getfield(ml.ml_get(sa, 1), 'subs')))
            setattr(A, str(ml.ml_getfield(ml.ml_get(sa, 1), 'subs')), ml.ml_dispatch('subsasgn', p, ml.ml_get(sa, ml.ml_colon(2, ml.ml_end(sa, 0, 1))), B))
        else:
            setattr(A, str(ml.ml_getfield(ml.ml_get(sa, 1), 'subs')), B)
    return A

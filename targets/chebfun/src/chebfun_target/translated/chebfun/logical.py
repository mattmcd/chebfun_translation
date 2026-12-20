"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/logical.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def logical(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_dispatch('addBreaksAtRoots', f)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.logical(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)), k)
        f = ml.ml_setfield(f, 'funs', _nested_tmp)
    tol = ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)
    f = ml.ml_setfield(f, 'pointValues', ml.ml_gt(ml.abs(ml.ml_getfield(f, 'pointValues')), tol))
    return f

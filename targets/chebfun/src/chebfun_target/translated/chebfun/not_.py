"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/not.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def not_(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    vs = ml.ml_empty()
    f = ml.ml_dispatch('addBreaksAtRoots', f)
    vs = ml.ml_dispatch('vscale', f)
    vs = ml.ml_set_cow(vs, 1, ml.ml_lt(vs, ml.eps))
    tol = ml.ml_mtimes(ml.eps, vs)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_not(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)), k)
        f = ml.ml_setfield(f, 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'pointValues', ml.ml_lt(ml.abs(ml.ml_getfield(f, 'pointValues')), tol))
    return f

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(F: Any = _UNSET, dim: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, dim, n) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) or ml.ml_bool(ml.isempty(dim)))):
        dim = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        n = 1
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.diff(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), dim, n), 1)
    F = ml.ml_setfield(F, 'components', _nested_tmp)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.diff(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), dim, n), 2)
    F = ml.ml_setfield(F, 'components', _nested_tmp)
    return F

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(F: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, k, dim) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.diff(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j), k, dim), j)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
    return F

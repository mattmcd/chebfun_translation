"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/vander.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vander(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    A = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')) or ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)))):
        ml.error('CHEBFUN:CHEBFUN:vander:row', 'Input must be a scalar-valued column CHEBFUN.')
    A = ml.cell(1, n)
    A = ml.ml_cell_set(A, chebfun(1, ml.ml_getfield(f, 'domain')), 1)
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
        A = ml.ml_cell_set(A, ml.ml_times(f, ml.ml_cell_get(A, j)), ml.ml_add(j, 1))
    A = ml.ml_horzcat(*ml.ml_cell_expand(A))
    A = ml.fliplr(A)
    return A

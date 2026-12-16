"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/toFunctionOut.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionOut(disc: Any = _UNSET, values: Any = _UNSET, cutoff: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, values, cutoff) if _a is not _UNSET])
    if values is not _UNSET:
        values = ml.ml_copy(values)
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.ml_getfield(disc, 'numIntervals'), 1)):
        values = ml.mat2cell(values, ml.ml_getfield(disc, 'dimension'))
    else:
        values = ml.ml_cell((values,))
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        m = cutoff
    else:
        m = ml.inf
    if ml.ml_bool(ml.ml_ne(ml.length(m), ml.numel(values))):
        m = ml.ml_mtimes(ml.max(m), ml.ones(ml.numel(values), 1))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(values))):
        coeffs = chebtech1.vals2coeffs(ml.ml_cell_get(values, k))
        coeffs = ml.ml_get(coeffs, ml.ml_colon(1, ml.min(ml.ml_get(m, k), ml.size(coeffs, 1))), ml.ML_COLON)
        values = ml.ml_cell_set(values, chebtech2.coeffs2vals(coeffs), k)
    f = chebfun(values, ml.ml_getfield(disc, 'domain'), 'chebkind', 2)
    return f

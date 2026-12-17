"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/toFunctionOut.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionOut(disc: Any = _UNSET, coeffs: Any = _UNSET, cutoff: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, coeffs, cutoff) if _a is not _UNSET])
    f = ml.ml_empty()
    c = ml.ml_empty()
    funs = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        m = cutoff
    else:
        m = ml.inf
    dom = ml.ml_getfield(disc, 'domain')
    c = ml.mat2cell(ml.full(coeffs), ml.ml_getfield(disc, 'dimension'))
    funs = ml.cell(ml.numel(c), 1)
    if ml.ml_bool(ml.ml_ne(ml.length(m), ml.numel(c))):
        m = ml.ml_mtimes(ml.max(m), ml.ones(ml.numel(c), 1))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(c))):
        coeffs = ml.ml_cell_get(c, k)
        c = ml.ml_cell_set(c, ml.ml_get(coeffs, ml.ml_colon(1, ml.min(ml.ml_get(m, k), ml.size(coeffs, 1))), ml.ML_COLON), k)
        ct = chebtech2(ml.ml_cell((ml.ml_empty(), ml.ml_cell_get(c, k))))
        funs = ml.ml_cell_set(funs, bndfun(ct, ml.struct('domain', ml.ml_get(dom, ml.ml_colon(k, ml.ml_add(k, 1))))), k)
    f = chebfun(funs)
    return f

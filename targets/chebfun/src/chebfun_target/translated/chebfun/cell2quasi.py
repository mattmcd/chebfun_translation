"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cell2quasi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cell2quasi(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    G = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.iscell(F))):
        ml.error('CHEBFUN:CHEBFUN:cell2quasi:notacell', 'Input must be a cell array of scalar CHEBFUN objects.')
    isCheb = ml.cellfun((lambda f: ml.isa(f, 'chebfun')), F)
    chebIdx = ml.find(isCheb)
    if ml.ml_bool(ml.isempty(chebIdx)):
        ml.error('CHEBFUN:CHEBFUN:cell2quasi:notacheb', 'Input must be a cell array of scalar CHEBFUN objects.')
    minSizeF = ml.cellfun((lambda f: ml.min(ml.size(f))), F)
    if ml.ml_bool(ml.ml_gt(ml.max(minSizeF), 1)):
        ml.error('CHEBFUN:CHEBFUN:cell2quasi:notascalar', 'Input must be a cell array of scalar CHEBFUN objects.')
    G = ml.ml_cell_get(F, ml.ml_get(chebIdx, 1))
    dom = ml.ml_getfield(G, 'domain')
    for k in ml.ml_iter(chebIdx):
        pass_ = ml.ml_dispatch('domainCheck', dom, ml.ml_cell_get(F, k))
        if ml.ml_bool(ml.ml_not(pass_)):
            ml.error('CHEBFUN:CHEBFUN:cell2quasi:domaion', 'Inconsistent domains.')
    zFun = ml.ml_mtimes(0, ml.ml_cell_get(F, ml.ml_get(chebIdx, 1)))
    for k in ml.ml_iter(ml.ml_colon(ml.numel(F), 1, ml.ml_neg(1))):
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(F, k))):
            F = ml.ml_cell_set(F, ml.ml_add(zFun, ml.ml_cell_get(F, k)), k)
        G = ml.ml_set_cow(G, ml.ml_cell_get(F, k), k)
    return G

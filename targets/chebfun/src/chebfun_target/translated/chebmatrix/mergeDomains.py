"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/mergeDomains.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mergeDomains(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    d = ml.ml_empty()
    doms = ml.ml_empty()
    doms = ml.cell(ml.size(varargin))
    for argCounter in ml.ml_iter(ml.ml_colon(1, _nargin)):
        item = ml.ml_cell_get(varargin, argCounter)
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(item)) and ml.ml_bool(ml.ml_gt(ml.length(item), 1)))):
            doms = ml.ml_cell_set(doms, item, argCounter)
        elif ml.ml_bool((ml.ml_bool(ml.isa(item, 'chebfun')) or ml.ml_bool(ml.isa(item, 'linBlock')))):
            doms = ml.ml_cell_set(doms, ml.ml_getfield(item, 'domain'), argCounter)
    doms = ml.ml_set_cow(doms, ml.ml_empty(), ml.cellfun(ml.isempty, doms))
    if ml.ml_bool(ml.ml_eq(ml.length(doms), 1)):
        d = ml.ml_cell_get(doms, 1)
        return d
    elif ml.ml_bool(ml.isempty(doms)):
        d = ml.ml_empty()
        return d
    domLengths = ml.cellfun(ml.length, doms)
    lengthMatch = ml.ml_not(ml.any(ml.ml_sub(domLengths, ml.ml_get(domLengths, 1))))
    if ml.ml_bool(lengthMatch):
        dom1 = ml.ml_cell_get(doms, 1)
        domMat = ml.cell2mat(ml.ml_ctranspose(ml.ml_get(doms, ml.ml_colon(2, ml.ml_end(doms, 0, 1)))))
        domainMatch = ml.ml_not(ml.any(ml.any(ml.bsxfun(ml.ml_sub, domMat, dom1))))
        if ml.ml_bool(domainMatch):
            d = dom1
        else:
            d = domain.merge(*ml.ml_cell_expand(doms))
    else:
        d = domain.merge(*ml.ml_cell_expand(doms))
    return d

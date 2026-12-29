"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def merge(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    newDom = ml.ml_empty()
    doms = ml.ml_empty()
    hscales = ml.ml_empty()
    doms = varargin
    doms = ml.cellfun((lambda dom: ml.double(dom)), doms, 'UniformOutput', ml.false)
    doms = ml.ml_set_cow(doms, ml.ml_empty(), ml.cellfun(ml.isempty, doms))
    newDom = ml.ml_empty()
    if ml.ml_bool(ml.isscalar(ml.ml_cell_get(varargin, ml.ml_end(varargin, 0, 1)))):
        tol = ml.ml_cell_get(varargin, ml.ml_end(varargin, 0, 1))
        doms = ml.ml_set_cow(doms, ml.ml_empty(), ml.ml_end(doms, 0, 1))
    else:
        hscales = ml.cellfun((lambda d: ml.norm(d, ml.inf)), doms)
        hscales = ml.ml_set_cow(hscales, 1, ml.isinf(hscales))
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.max(hscales))
    ends = ml.cellfun((lambda dom: ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))), doms, 'UniformOutput', ml.false)
    diffEnds = ml.ml_sub(ml.cell2mat(ml.ml_transpose(ends)), ml.repmat(ml.ml_cell_get(ends, 1), ml.numel(doms), 1))
    if ml.ml_bool(ml.any(ml.ml_gt(ml.ml_get(diffEnds, ml.ML_COLON), tol))):
        ml.error('CHEBFUN:DOMAIN:merge:incompat', 'Incompatible domains.')
    j = 1
    while ml.ml_bool(ml.ml_not(ml.isempty(doms))):
        newDom = ml.ml_set_cow(newDom, ml.min(ml.cellfun(ml.min, doms)), j)
        for k in ml.ml_iter(ml.ml_colon(ml.numel(doms), 1, ml.ml_neg(1))):
            _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(doms, k), ml.ml_empty(), ml.ml_and(ml.isinf(ml.ml_cell_get(doms, k)), ml.ml_lt(ml.ml_cell_get(doms, k), 0)))
            doms = ml.ml_cell_set(doms, _nested_tmp, k)
            _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(doms, k), ml.ml_empty(), ml.ml_lt(ml.ml_cell_get(doms, k), ml.ml_add(ml.ml_get(newDom, j), tol)))
            doms = ml.ml_cell_set(doms, _nested_tmp, k)
            if ml.ml_bool(ml.isempty(ml.ml_cell_get(doms, k))):
                doms = ml.ml_set_cow(doms, ml.ml_empty(), k)
            if ml.ml_bool((ml.ml_bool(ml.isinf(ml.ml_get(newDom, j))) and ml.ml_bool(ml.ml_gt(ml.ml_get(newDom, j), 0)))):
                doms = ml.ml_empty()
                break
        j = ml.ml_add(j, 1)
    return newDom

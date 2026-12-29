"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        ml.error('CHEBFUN:CHEBFUN:chebcoeffs:quasia', 'CHEBCOEFFS does not support quasimatrices.')
    argin = ml.ml_cell()
    N = ml.ml_empty()
    numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    kind = 1
    while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
        if ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('chebkind', 'kind'))))):
            kind = ml.ml_cell_get(varargin, 2)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(1, 2))
        else:
            argin = ml.ml_horzcat(argin, ml.ml_cell_get(varargin, 1))
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
    if ml.ml_bool(ml.ml_gt(ml.numel(argin), 0)):
        N = ml.ml_cell_get(argin, 1)
    if ml.ml_bool(ml.ml_ne(numFuns, 1)):
        f = ml.ml_dispatch('merge', f)
        numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    if ml.ml_bool((ml.ml_bool(ml.isempty(N)) and ml.ml_bool(ml.ml_gt(numFuns, 1)))):
        ml.error('CHEBFUN:CHEBFUN:chebcoeffs:inputN', 'Input N is required for piecewise CHEBFUN objects.')
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(N))) and ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(N))) or ml.ml_bool(ml.isnan(N)))))):
        ml.error('CHEBFUN:CHEBFUN:chebcoeffs:inputN', 'Input N must be a scalar.')
    if ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(f, 'domain')))):
        ml.error('CHEBFUN:CHEBFUN:chebcoeffs:infint', 'Infinite intervals are not supported here.')
    if ml.ml_bool(ml.ml_eq(numFuns, 1)):
        out = ml.chebcoeffs(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), N, kind)
    else:
        d = ml.ml_getfield(f, 'domain')
        x = chebfun(ml.ml_vertcat(ml.ml_get(d, 1), ml.ml_get(d, ml.ml_end(d, 0, 1))), ml.ml_horzcat(ml.ml_get(d, 1), ml.ml_get(d, ml.ml_end(d, 0, 1))))
        w = ml.sqrt(ml.ml_times(ml.ml_sub(x, ml.ml_get(d, 1)), ml.ml_sub(ml.ml_get(d, ml.ml_end(d, 0, 1)), x)))
        if ml.ml_bool(ml.ml_eq(kind, 1)):
            w = ml.ml_rdivide(1, w)
        T = ml.ml_dispatch('chebpoly', ml.ml_colon(0, ml.ml_sub(N, 1)), d, kind)
        numCols = ml.ml_dispatch('numColumns', f)
        out = ml.zeros(N, numCols)
        for j in ml.ml_iter(ml.ml_colon(1, numCols)):
            fjw = ml.ml_times(ml.ml_dispatch('extractColumns', f, j), w)
            out = ml.ml_set_cow(out, ml.ml_dispatch('innerProduct', fjw, T), ml.ML_COLON, j)
        if ml.ml_bool(ml.ml_eq(kind, 1)):
            out = ml.ml_set_cow(out, ml.ml_mrdivide(ml.ml_get(out, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
        out = ml.ml_mtimes(ml.ml_mrdivide(2, ml.pi), out)
    return out

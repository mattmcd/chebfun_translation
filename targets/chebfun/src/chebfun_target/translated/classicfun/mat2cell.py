"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2cell(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, M, N) if _a is not _UNSET])
    g = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    m = ml.size(ml.ml_getfield(f, 'onefun'), 2)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        M = 1
        N = ml.ones(1, m)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        N = M
        M = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(M))) or ml.ml_bool(ml.ml_ne(M, 1)))):
        ml.error('CHEBFUN:CLASSICFUN:mat2cell:size', ml.ml_horzcat('Input arguments, M and N, must sum to each dimension of the', ' input size, [1,%d].'), ml.size(ml.ml_getfield(f, 'onefun'), 2))
    oneFuns = ml.mat2cell(ml.ml_getfield(f, 'onefun'), M, N)
    g = ml.cell(1, ml.numel(N))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(N))):
        data = ml.ml_setfield(data, 'domain', ml.ml_getfield(f, 'domain'))
        g = ml.ml_cell_set(g, f.make(ml.ml_cell_get(oneFuns, k), data), k)
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2cell(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, M, N) if _a is not _UNSET])
    g = ml.ml_empty()
    gk = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(f, 'values'))
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        M = 1
        N = ml.ones(1, m)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        N = M
        M = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(M))) or ml.ml_bool(ml.ml_ne(M, 1)))):
        ml.error('CHEBFUN:TRIGTECH:mat2cell:size', ml.ml_horzcat('Input arguments M and N must sum to each dimension of the', ' input matrix size, [1,%d].'), ml.size(ml.ml_getfield(f, 'values'), 2))
    values = ml.mat2cell(ml.ml_getfield(f, 'values'), n, N)
    coeffs = ml.mat2cell(ml.ml_getfield(f, 'coeffs'), n, N)
    isReal = ml.mat2cell(ml.ml_getfield(f, 'isReal'), 1, N)
    g = ml.cell(1, ml.numel(N))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(N))):
        gk = f.make()
        gk = ml.ml_setfield(gk, 'ishappy', ml.ml_getfield(f, 'ishappy'))
        gk = ml.ml_setfield(gk, 'values', ml.ml_cell_get(values, k))
        gk = ml.ml_setfield(gk, 'coeffs', ml.ml_cell_get(coeffs, k))
        gk = ml.ml_setfield(gk, 'isReal', ml.ml_cell_get(isReal, k))
        g = ml.ml_cell_set(g, gk, k)
    return g

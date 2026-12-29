"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isnumeric(A)) and ml.ml_bool(ml.ml_eq(ml.numel(A), 1)))):
        C = scalarTimes(B, A)
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(B)) and ml.ml_bool(ml.ml_eq(ml.numel(B), 1)))):
        C = scalarTimes(A, B)
    elif ml.ml_bool(ml.isnumeric(B)):
        C = matrixTimes(A, B)
    else:
        if ml.ml_bool(ml.ml_not(ml.isa(A, 'chebmatrix'))):
            A = chebmatrix(A)
        elif ml.ml_bool(ml.ml_not(ml.isa(B, 'chebmatrix'))):
            B = chebmatrix(B)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
        m = _out_0
        n = _out_1
        Adata = ml.ml_getfield(A, 'blocks')
        Bdata = ml.ml_getfield(B, 'blocks')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, B)
        nB = _out_0
        p = _out_1
        if ml.ml_bool(ml.ml_ne(n, nB)):
            ml.error('CHEBFUN:CHEBMATRIX:mtimes:dims', 'Operand inner dimensions must agree.')
        C = ml.cell(m, p)
        for i in ml.ml_iter(ml.ml_colon(1, m)):
            for j in ml.ml_iter(ml.ml_colon(1, p)):
                u = ml.ml_mtimes(ml.ml_cell_get(Adata, i, 1), ml.ml_cell_get(Bdata, 1, j))
                for k in ml.ml_iter(ml.ml_colon(2, n)):
                    u = ml.ml_add(u, ml.ml_mtimes(ml.ml_cell_get(Adata, i, k), ml.ml_cell_get(Bdata, k, j)))
                C = ml.ml_cell_set(C, u, i, j)
        if ml.ml_bool(ml.all(ml.all(ml.cellfun(ml.isnumeric, C)))):
            C = ml.cell2mat(C)
        else:
            C = chebmatrix(C)
    return C

def scalarTimes(A: Any = _UNSET, z: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
    m = _out_0
    n = _out_1
    C = ml.cell(m, n)
    for i in ml.ml_iter(ml.ml_colon(1, m)):
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            C = ml.ml_cell_set(C, ml.ml_mtimes(z, ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), i, j)), i, j)
    C = chebmatrix(C)
    return C

def matrixTimes(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    m = ml.size(A, 1)
    C = ml.cell(m, ml.size(B, 2))
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        tmp = ml.ml_horzcat(*ml.ml_as_csl(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), k, ml.ML_COLON)))
        if ml.ml_bool(ml.isa(tmp, 'chebfun')):
            tmp = ml.ml_dispatch('quasi2cheb', tmp)
        if ml.ml_bool(ml.isvector(B)):
            C = ml.ml_set_cow(C, ml.ml_mtimes(tmp, B), k)
        else:
            C = ml.ml_set_cow(C, ml.num2cell(ml.ml_mtimes(tmp, B)), k, ml.ML_COLON)
    C = chebmatrix(C)
    return C

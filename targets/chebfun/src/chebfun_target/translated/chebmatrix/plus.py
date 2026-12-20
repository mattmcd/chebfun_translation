"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(A, 'chebmatrix'))):
        C = ml.ml_add(B, A)
        return C
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
    m = _out_0
    n = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, B)
    mB = _out_0
    nB = _out_1
    if ml.ml_bool(ml.isnumeric(B)):
        C = A
        if ml.ml_bool(ml.ml_eq(ml.max(mB, nB), 1)):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(C, 'blocks')))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(C, 'blocks'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(C, 'blocks', False), k), B), k)
                C = ml.ml_setfield(C, 'blocks', _nested_tmp)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(m, mB)) and ml.ml_bool(ml.ml_eq(n, nB)))):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(C, 'blocks')))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(C, 'blocks'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(C, 'blocks', False), k), ml.ml_get(B, k)), k)
                C = ml.ml_setfield(C, 'blocks', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBMATRIX:plus:sizeMismatch1', 'Operands must have the same size.')
        return C
    if ml.ml_bool(ml.ml_not(ml.isa(B, 'chebmatrix'))):
        B = chebmatrix(ml.ml_cell((B,)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, B)
        mB = _out_0
        nB = _out_1
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(m, mB)) or ml.ml_bool(ml.ml_ne(n, nB)))):
        ml.error('CHEBFUN:CHEBMATRIX:plus:sizeMismatch2', 'Operands must have the same size.')
    C = ml.cell(m, n)
    for i in ml.ml_iter(ml.ml_colon(1, m)):
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            C = ml.ml_cell_set(C, ml.ml_add(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), i, j), ml.ml_cell_get(ml.ml_getfield(B, 'blocks', False), i, j)), i, j)
    C = chebmatrix(C)
    return C

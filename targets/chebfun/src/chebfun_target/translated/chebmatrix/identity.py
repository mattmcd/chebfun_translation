"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/identity.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def identity(A: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    if ml.ml_bool(ml.ml_ne(ml.size(A, 1), ml.size(A, 2))):
        ml.error('CHEBFUN:CHEBMATRIX:identity:notSquare', 'Chebmatrix must be square.')
    I = chebmatrix(ml.ml_getfield(A, 'blocks'))
    isFun = ml.ml_dispatch('isFunVariable', A)
    n = ml.size(A, 1)
    d = ml.ml_getfield(A, 'domain')
    for i in ml.ml_iter(ml.ml_colon(1, n)):
        if ml.ml_bool(ml.ml_get(isFun, i)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), operatorBlock.eye(d), i, i)
            I = ml.ml_setfield(I, 'blocks', _nested_tmp)
        else:
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), 1, i, i)
            I = ml.ml_setfield(I, 'blocks', _nested_tmp)
        for j in ml.ml_iter(ml.ml_horzcat(ml.ml_colon(1, ml.ml_sub(i, 1)), ml.ml_colon(ml.ml_add(i, 1), n))):
            if ml.ml_bool(ml.ml_get(isFun, i)):
                if ml.ml_bool(ml.ml_get(isFun, j)):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), operatorBlock.zeros(d), i, j)
                    I = ml.ml_setfield(I, 'blocks', _nested_tmp)
                else:
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), chebfun(0, d), i, j)
                    I = ml.ml_setfield(I, 'blocks', _nested_tmp)
            else:
                if ml.ml_bool(ml.ml_get(isFun, j)):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), functionalBlock.zero(d), i, j)
                    I = ml.ml_setfield(I, 'blocks', _nested_tmp)
                else:
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(I, 'blocks'), 0, i, j)
                    I = ml.ml_setfield(I, 'blocks', _nested_tmp)
    return I

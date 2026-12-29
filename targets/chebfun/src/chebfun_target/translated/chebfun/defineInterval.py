"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/defineInterval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def defineInterval(f: Any = _UNSET, subInt: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.any(ml.ml_le(ml.diff(subInt), 0))):
        ml.error('CHEBFUN:CHEBFUN:defineInterval:invalidDomain', 'Not a valid domain.')
    numColsF = ml.ml_dispatch('numColumns', f)
    if ml.ml_bool(ml.isnumeric(g)):
        if ml.ml_bool(ml.ml_eq(ml.size(g, 2), 1)):
            g = ml.repmat(g, 1, numColsF)
        if ml.ml_bool(ml.ml_eq(ml.numel(g), 0)):
            g = chebfun()
        else:
            g = chebfun(g, subInt)
    else:
        g = ml.ml_dispatch('restrict', g, subInt)
    if ml.ml_bool(ml.isempty(f)):
        f = g
        return f
    numColsG = ml.ml_dispatch('numColumns', g)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(g))) and ml.ml_bool(ml.ml_ne(numColsG, numColsF)))):
        ml.error('CHEBFUN:CHEBFUN:defineInterval:numCols', 'Dimensions of matrices being concatenated are not consistent.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
        f = columnsDefineInterval(f, subInt, g)
    else:
        f = ml.ml_dispatch('cheb2cell', f)
        g = ml.ml_dispatch('cheb2cell', g)
        for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
            h = ml.ml_set_cow(h, columnsDefineInterval(ml.ml_cell_get(f, k), subInt, ml.ml_cell_get(g, k)), k)
        f = h
    return f

def columnsDefineInterval(f: Any = _UNSET, subInt: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    fRight = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isempty(g))):
        if ml.ml_bool(ml.ml_lt(ml.ml_get(subInt, ml.ml_end(subInt, 0, 1)), ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 1))):
            padding = chebfun(0, ml.ml_horzcat(ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)))
            f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_getfield(g, 'domain'), ml.ml_getfield(f, 'domain')))
            f = ml.ml_setfield(f, 'funs', ml.ml_horzcat(ml.ml_getfield(g, 'funs'), ml.ml_getfield(padding, 'funs'), ml.ml_getfield(f, 'funs')))
            f = ml.ml_setfield(f, 'pointValues', ml.ml_vertcat(ml.ml_getfield(g, 'pointValues'), ml.ml_getfield(f, 'pointValues')))
        elif ml.ml_bool(ml.ml_gt(ml.ml_get(subInt, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))):
            padding = chebfun(0, ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), ml.ml_get(ml.ml_getfield(g, 'domain', False), 1)))
            f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain')))
            f = ml.ml_setfield(f, 'funs', ml.ml_horzcat(ml.ml_getfield(f, 'funs'), ml.ml_getfield(padding, 'funs'), ml.ml_getfield(g, 'funs')))
            f = ml.ml_setfield(f, 'pointValues', ml.ml_vertcat(ml.ml_getfield(f, 'pointValues'), ml.ml_getfield(g, 'pointValues')))
        else:
            fLeft = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(subInt, 1)))
            fRight = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(subInt, ml.ml_end(subInt, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            f = ml.ml_setfield(f, 'funs', ml.ml_horzcat(ml.ml_getfield(fLeft, 'funs'), ml.ml_getfield(g, 'funs'), ml.ml_getfield(fRight, 'funs')))
            f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_get(ml.ml_getfield(fLeft, 'domain', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(fLeft, 'domain', False), 0, 1), 1))), ml.ml_getfield(g, 'domain'), ml.ml_get(ml.ml_getfield(fRight, 'domain', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(fRight, 'domain', False), 0, 1)))))
            f = ml.ml_setfield(f, 'pointValues', ml.ml_vertcat(ml.ml_get(ml.ml_getfield(fLeft, 'pointValues', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(fLeft, 'pointValues', False), 0, 2), 1)), ml.ML_COLON), ml.ml_getfield(g, 'pointValues'), ml.ml_get(ml.ml_getfield(fRight, 'pointValues', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(fRight, 'pointValues', False), 0, 2)), ml.ML_COLON)))
    else:
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(subInt, 2), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(subInt, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 2))))):
            ml.error('CHEBFUN:CHEBFUN:defineInterval:badremoveinterval', 'Interval to be removed is outside the domain.')
        else:
            fLeft = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(subInt, 1)))
            fRight = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_get(subInt, ml.ml_end(subInt, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            if ml.ml_bool(ml.isempty(fRight)):
                f = fLeft
            elif ml.ml_bool(ml.isempty(fLeft)):
                f = fRight
            else:
                newEnds = ml.ml_add(ml.ml_sub(ml.ml_getfield(fRight, 'domain'), ml.ml_get(ml.ml_getfield(fRight, 'domain', False), 1)), ml.ml_get(ml.ml_getfield(fLeft, 'domain', False), ml.ml_end(ml.ml_getfield(fLeft, 'domain', False), 0, 1)))
                for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(fRight, 'funs')))):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(fRight, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(fRight, 'funs', False), j), ml.ml_get(newEnds, ml.ml_colon(j, ml.ml_add(j, 1)))), j)
                    fRight = ml.ml_setfield(fRight, 'funs', _nested_tmp)
                f = ml.ml_setfield(f, 'funs', ml.ml_horzcat(ml.ml_getfield(fLeft, 'funs'), ml.ml_getfield(fRight, 'funs')))
                f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_get(ml.ml_getfield(fLeft, 'domain', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(fLeft, 'domain', False), 0, 1), 1))), newEnds))
                f = ml.ml_setfield(f, 'pointValues', ml.ml_vertcat(ml.ml_get(ml.ml_getfield(fLeft, 'pointValues', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(fLeft, 'pointValues', False), 0, 2), 1)), ml.ML_COLON), ml.ml_getfield(fRight, 'pointValues')))
    return f

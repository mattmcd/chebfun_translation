"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))):
        f = ml.ml_add(g, f)
        return f
    elif ml.ml_bool(ml.isempty(g)):
        f = ml.ml_empty()
        return f
    elif ml.ml_bool(ml.isnumeric(g)):
        if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
            if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
                g = ml.ml_transpose(g)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), g), k)
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(f, 'pointValues'), 2), 1)) and ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)))):
                f = ml.ml_setfield(f, 'pointValues', ml.repmat(ml.ml_getfield(f, 'pointValues'), 1, ml.size(g, 2)))
            if ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)):
                g = ml.repmat(g, ml.length(ml.ml_getfield(f, 'domain')), 1)
            f = ml.ml_setfield(f, 'pointValues', ml.ml_add(ml.ml_getfield(f, 'pointValues'), g))
        else:
            numCols = ml.numel(f)
            if ml.ml_bool(ml.isscalar(g)):
                g = ml.repmat(g, 1, numCols)
            elif ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.length(g), numCols)) or ml.ml_bool(ml.ml_ne(ml.min(ml.size(g)), 1)))):
                ml.error('CHEBFUN:CHEBFUN:plus:dims', 'Matrix dimensions must agree.')
            if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
                g = ml.ml_transpose(g)
            for k in ml.ml_iter(ml.ml_colon(1, numCols)):
                f = ml.ml_set_cow(f, ml.ml_add(ml.ml_get(f, k), ml.ml_get(g, k)), k)
    elif ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun'))):
        ml.error('CHEBFUN:CHEBFUN:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    elif ml.ml_bool(ml.isempty(f)):
        return f
    else:
        if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'), ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed'))):
            ml.error('CHEBFUN:CHEBFUN:plus:matdim', 'Matrix dimensions must agree. (One input is transposed).')
        ml.ml_dispatch('dimCheck', f, g)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1)))) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1))))):
                g = chebfun(g, ml.ml_getfield(g, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech'))
            elif ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1))) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1)))))):
                f = chebfun(f, ml.ml_getfield(f, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
            f = _out_0
            g = _out_1
            f = ml.ml_setfield(f, 'pointValues', ml.ml_add(ml.ml_getfield(f, 'pointValues'), ml.ml_getfield(g, 'pointValues')))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)), k)
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
        else:
            f = ml.ml_dispatch('cheb2cell', f)
            g = ml.ml_dispatch('cheb2cell', g)
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                for k in ml.ml_iter(ml.ml_colon(ml.numel(g), 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, ml.ml_add(ml.ml_cell_get(f, 1), ml.ml_cell_get(g, k)), k)
            elif ml.ml_bool(ml.ml_eq(ml.numel(g), 1)):
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, ml.ml_add(ml.ml_cell_get(f, k), ml.ml_cell_get(g, 1)), k)
            else:
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, ml.ml_add(ml.ml_cell_get(f, k), ml.ml_cell_get(g, k)), k)
            f = h
    f = ml.ml_dispatch('thresholdBreakpointValues', f)
    return f

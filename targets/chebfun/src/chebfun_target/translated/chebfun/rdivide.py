"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfuneps = LazySymbol('chebfun_target.translated.chebfuneps', 'chebfuneps')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, pref) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun()
        return h
    if ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(ml.ml_not(ml.any(f))))):
        h = ml.ml_mtimes(0, g)
        return h
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        pref = chebfunpref()
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.isa(g, 'chebfun')))):
        if ml.ml_bool(ml.ml_ne(ml.ml_dispatch('numColumns', f), ml.ml_dispatch('numColumns', g))):
            if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', f), 1)):
                h = g
                for k in ml.ml_iter(ml.ml_colon(1, ml.ml_dispatch('numColumns', g))):
                    h = ml.ml_set_cow(h, ml.ml_rdivide(f, ml.ml_get(g, k)), k)
            elif ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', g), 1)):
                h = f
                for k in ml.ml_iter(ml.ml_colon(1, ml.ml_dispatch('numColumns', f))):
                    h = ml.ml_set_cow(h, ml.ml_rdivide(ml.ml_get(f, k), g), k)
            else:
                ml.error('CHEBFUN:CHEBFUN:rdivide:quasi', 'Chebfun quasimatrix dimensions must agree.')
            return h
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1)))) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1))))):
                g = chebfun(g, ml.ml_getfield(g, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech'))
            elif ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1))) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1)))))):
                f = chebfun(f, ml.ml_getfield(f, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'))
            h = columnRdivide(f, g, pref)
        else:
            f = ml.mat2cell(f)
            g = ml.mat2cell(g)
            for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnRdivide(ml.ml_cell_get(f, k), ml.ml_cell_get(g, k), pref), k)
    elif ml.ml_bool(ml.isa(f, 'chebfun')):
        numColsF = ml.ml_dispatch('numColumns', f)
        numelF = ml.numel(f)
        numelG = ml.numel(g)
        if ml.ml_bool(ml.ml_eq(numColsF, 1)):
            h = columnRdivide(f, g, pref)
        elif ml.ml_bool(ml.ml_eq(numelG, 1)):
            for k in ml.ml_iter(ml.ml_colon(numelF, 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnRdivide(ml.ml_get(f, k), g, pref), k)
        elif ml.ml_bool(ml.ml_eq(numelG, numColsF)):
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                h = columnRdivide(f, g, pref)
            else:
                f = ml.mat2cell(f)
                for k in ml.ml_iter(ml.ml_colon(numColsF, 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, columnRdivide(ml.ml_cell_get(f, k), ml.ml_get(g, k), pref), k)
        else:
            ml.error('CHEBFUN:CHEBFUN:rdivide:dim', 'Chebfun quasimatrix dimensions must agree.')
    else:
        numColsG = ml.ml_dispatch('numColumns', g)
        numelF = ml.numel(f)
        numelG = ml.numel(g)
        if ml.ml_bool(ml.ml_eq(numColsG, 1)):
            for k in ml.ml_iter(ml.ml_colon(numelF, 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnRdivide(ml.ml_get(f, k), g, pref), k)
            h = ml.ml_dispatch('quasi2cheb', h)
        elif ml.ml_bool(ml.ml_eq(numelF, 1)):
            g = ml.mat2cell(g)
            for k in ml.ml_iter(ml.ml_colon(numColsG, 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnRdivide(f, ml.ml_cell_get(g, k), pref), k)
            try:
                h = ml.ml_dispatch('quasi2cheb', h)
            except Exception:
                pass
        elif ml.ml_bool(ml.ml_eq(numelF, numColsG)):
            g = ml.mat2cell(g)
            for k in ml.ml_iter(ml.ml_colon(numColsG, 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnRdivide(ml.ml_get(f, k), ml.ml_cell_get(g, k), pref), k)
            try:
                h = ml.ml_dispatch('quasi2cheb', h)
            except Exception:
                pass
        else:
            ml.error('CHEBFUN:CHEBFUN:rdivide:dim', 'Chebfun quasimatrix dimensions must agree.')
    return h

def columnRdivide(f: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(g)):
        if ml.ml_bool(ml.any(ml.ml_eq(g, 0))):
            ml.error('CHEBFUN:CHEBFUN:rdivide:columnRdivide:divisionByZero', 'Division by zero.')
        h = ml.ml_times(f, ml.ml_rdivide(1, g))
        return h
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
        if ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k))):
            ml.error('CHEBFUN:CHEBFUN:rdivide:columnRdivide:divisionByZeroChebfun', 'Division by CHEBFUN with identically zero FUN.')
    g = ml.ml_dispatch('addBreaksAtRoots', g, pref)
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN:rdivide:columnRdivide:domain', 'Inconsistent domains.')
        if ml.ml_bool(ml.xor(ml.ml_getfield(f, 'isTransposed'), ml.ml_getfield(g, 'isTransposed'))):
            ml.error('CHEBFUN:CHEBFUN:rdivide:columnRdivide:dim', 'Matrix dimension do not agree (transposed)')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
        f = _out_0
        g = _out_1
        h = g
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)), k)
            h = ml.ml_setfield(h, 'funs', _nested_tmp)
        h = ml.ml_setfield(h, 'pointValues', ml.ml_rdivide(ml.ml_getfield(f, 'pointValues'), ml.ml_getfield(g, 'pointValues')))
        hpv = ml.ml_getfield(h, 'pointValues')
        fpv = ml.ml_getfield(f, 'pointValues')
        gpv = ml.ml_getfield(g, 'pointValues')
        idx = ml.ml_or(ml.ml_and(ml.isnan(hpv), ml.ml_not(ml.ml_or(ml.isnan(fpv), ml.isnan(gpv)))), ml.ml_and(ml.isinf(hpv), ml.ml_lt(ml.abs(fpv), ml.ml_mtimes(ml.ml_mtimes(100, chebfuneps()), ml.ml_dispatch('vscale', f)))))
        if ml.ml_bool(ml.any(idx)):
            pvavg = ml.ml_mrdivide(ml.ml_add(ml.feval(h, ml.ml_getfield(h, 'domain'), 'left'), ml.feval(h, ml.ml_getfield(h, 'domain'), 'right')), 2)
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(h, 'pointValues'), ml.ml_get(pvavg, idx), idx)
            h = ml.ml_setfield(h, 'pointValues', _nested_tmp)
    else:
        h = g
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_rdivide(f, ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)), k)
            h = ml.ml_setfield(h, 'funs', _nested_tmp)
        h = ml.ml_setfield(h, 'pointValues', ml.ml_rdivide(f, ml.ml_getfield(g, 'pointValues')))
    return h

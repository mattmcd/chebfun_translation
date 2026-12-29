"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, b: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, b, pref) if _a is not _UNSET])
    g = ml.ml_empty()
    g = chebfun()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(b)))):
        return g
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        pref = chebfunpref()
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.isa(b, 'chebfun')))):
        ml.ml_dispatch('dimCheck', f, b)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(b), 1)))):
            g = columnPower(f, b, pref)
        else:
            f = ml.mat2cell(f)
            b = ml.mat2cell(b)
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                for k in ml.ml_iter(ml.ml_colon(ml.numel(b), 1, ml.ml_neg(1))):
                    g = ml.ml_set_cow(g, columnPower(ml.ml_cell_get(f, 1), ml.ml_cell_get(b, k), pref), k)
            elif ml.ml_bool(ml.ml_eq(ml.numel(b), 1)):
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    g = ml.ml_set_cow(g, columnPower(ml.ml_cell_get(f, k), ml.ml_cell_get(b, 1), pref), k)
            else:
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    g = ml.ml_set_cow(g, columnPower(ml.ml_cell_get(f, k), ml.ml_cell_get(b, k), pref), k)
    elif ml.ml_bool(ml.isa(f, 'chebfun')):
        numColsF = ml.ml_dispatch('numColumns', f)
        numelF = ml.numel(f)
        numelB = ml.numel(b)
        if ml.ml_bool(ml.ml_eq(numColsF, 1)):
            for k in ml.ml_iter(ml.ml_colon(numelB, 1, ml.ml_neg(1))):
                g = ml.ml_set_cow(g, columnPower(f, ml.ml_get(b, k), pref), k)
            g = ml.ml_dispatch('quasi2cheb', g)
        elif ml.ml_bool(ml.ml_eq(numelB, 1)):
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                g = columnPower(f, b, pref)
            else:
                for k in ml.ml_iter(ml.ml_colon(numelF, 1, ml.ml_neg(1))):
                    g = ml.ml_set_cow(g, columnPower(ml.ml_get(f, k), b, pref), k)
        elif ml.ml_bool(ml.ml_eq(numelB, numColsF)):
            f = ml.mat2cell(f)
            for k in ml.ml_iter(ml.ml_colon(numColsF, 1, ml.ml_neg(1))):
                g = ml.ml_set_cow(g, columnPower(ml.ml_cell_get(f, k), ml.ml_get(b, k), pref), k)
        else:
            ml.error('CHEBFUN:CHEBFUN:power:dim', 'Chebfun quasimatrix dimensions must agree.')
    else:
        numColsB = ml.ml_dispatch('numColumns', b)
        numelF = ml.numel(f)
        numelB = ml.numel(b)
        if ml.ml_bool(ml.ml_eq(numColsB, 1)):
            for k in ml.ml_iter(ml.ml_colon(numelF, 1, ml.ml_neg(1))):
                g = ml.ml_set_cow(g, columnPower(ml.ml_get(f, k), b, pref), k)
            g = ml.ml_dispatch('quasi2cheb', g)
        elif ml.ml_bool(ml.ml_eq(numelF, 1)):
            if ml.ml_bool(ml.ml_eq(numelB, 1)):
                g = columnPower(f, b, pref)
            else:
                b = ml.mat2cell(b)
                for k in ml.ml_iter(ml.ml_colon(numelB, 1, ml.ml_neg(1))):
                    g = ml.ml_set_cow(g, columnPower(f, ml.ml_cell_get(b, k), pref), k)
        elif ml.ml_bool(ml.ml_eq(numelF, numColsB)):
            b = ml.mat2cell(b)
            for k in ml.ml_iter(ml.ml_colon(numColsB, 1, ml.ml_neg(1))):
                g = ml.ml_set_cow(g, columnPower(ml.ml_get(f, k), ml.ml_cell_get(b, k), pref), k)
            if ml.ml_bool(ml.ml_eq(numelB, 1)):
                g = ml.ml_dispatch('quasi2cheb', g)
        else:
            ml.error('CHEBFUN:CHEBFUN:power:dim', 'Chebfun quasimatrix dimensions must agree.')
    return g

def columnPower(f: Any = _UNSET, b: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.isa(b, 'chebfun')))):
        if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', b))))):
            f = chebfun(f)
        g = ml.compose(f, ml.ml_power, b, pref)
    elif ml.ml_bool(ml.isa(f, 'chebfun')):
        if ml.ml_bool(ml.ml_eq(b, 0)):
            vals = ml.ones(1, ml.ml_dispatch('numColumns', f))
            g = chebfun(vals, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
        elif ml.ml_bool(ml.ml_eq(b, 1)):
            g = f
        elif ml.ml_bool(ml.ml_eq(b, 2)):
            g = ml.ml_times(f, f)
        elif ml.ml_bool((ml.ml_bool(ml.ml_gt(b, 0)) and ml.ml_bool(ml.ml_eq(ml.round(b), b)))):
            if ml.ml_bool(ml.ml_dispatch('issing', f)):
                g = f
                numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
                for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), b), k)
                    g = ml.ml_setfield(g, 'funs', _nested_tmp)
                g = ml.ml_setfield(g, 'pointValues', ml.ml_power(ml.ml_getfield(g, 'pointValues'), b))
            else:
                g = ml.compose(f, (lambda b=b: (lambda x: ml.ml_power(x, b)))())
        else:
            if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
                f = ml.ml_dispatch('cheb2cell', f)
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    f = ml.ml_cell_set(f, columnPower(ml.ml_cell_get(f, k), b, pref), k)
                g = quasimatrix(f)
                return g
            if ml.ml_bool((ml.ml_bool(ml.isreal(f)) or ml.ml_bool(ml.ml_eq(ml.round(b), b)))):
                f = ml.ml_dispatch('addBreaksAtRoots', f)
            else:
                r = ml.ml_dispatch('getRootsForBreaks', ml.imag(f))
                f = ml.ml_dispatch('addBreaks', f, r)
            numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
            g = f
            for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), b), k)
                g = ml.ml_setfield(g, 'funs', _nested_tmp)
            g = ml.ml_setfield(g, 'pointValues', ml.ml_power(ml.ml_getfield(g, 'pointValues'), b))
    else:
        g = ml.compose(b, (lambda f=f: (lambda x: ml.ml_power(f, x)))(), pref)
    return g

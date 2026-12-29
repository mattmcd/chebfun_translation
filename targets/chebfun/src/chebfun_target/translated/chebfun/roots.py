"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        r = ml.ml_empty()
        return r
    rootsPref = parseInputs(F, *(varargin[0] if varargin else ()))
    r = ml.cell(1, ml.numel(F))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        r = ml.ml_cell_set(r, columnRoots(ml.ml_get(F, k), rootsPref), k)
    if ml.ml_bool(ml.ml_gt(ml.numel(F), 1)):
        l = ml.cellfun(ml.length, r)
        ml_ = ml.max(l)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            r = ml.ml_cell_set(r, ml.ml_vertcat(ml.ml_cell_get(r, k), ml.ml_nan(ml.ml_sub(ml_, ml.ml_get(l, k)), 1)), k)
    r = ml.cell2mat(r)
    return r

def columnRoots(f: Any = _UNSET, rootsPref: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    rk = ml.ml_empty()
    hs = ml.ml_dispatch('hscale', f)
    vs = ml.ml_dispatch('vscale', f)
    htol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), hs)
    vtol = ml.ml_mtimes(ml.eps, vs)
    dom = ml.ml_getfield(f, 'domain')
    numCols = ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2)
    NaNRow = ml.ml_nan(1, numCols)
    r = NaNRow
    index = ml.ml_lt(ml.abs(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), 1, ml.ML_COLON)), ml.ml_mtimes(vs, ml.eps))
    if ml.ml_bool(ml.any(index)):
        r = ml.ml_set_cow(r, ml.ml_get(dom, 1), index)
    funs = ml.ml_getfield(f, 'funs')
    numFuns = ml.numel(funs)
    for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
        rk = ml.roots(ml.ml_cell_get(funs, k), rootsPref)
        if ml.ml_bool(ml.ml_not(ml.isempty(r))):
            rk = ml.ml_set_cow(rk, ml.NaN, ml.ml_lt(ml.abs(ml.bsxfun(ml.ml_sub, ml.max(r, ml.ml_empty(), 1), rk)), htol))
        r = ml.ml_vertcat(r, rk)
        index = ml.ml_false(1, numCols)
        if ml.ml_bool(ml.ml_getfield(rootsPref, 'breakRoot')):
            index = ml.ml_lt(ml.abs(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ml_add(k, 1), ml.ML_COLON)), vtol)
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(rootsPref, 'jumpRoot')) and ml.ml_bool(ml.ml_lt(k, numFuns)))):
            index = ml.ml_or(index, ml.ml_le(ml.ml_times(ml.get(ml.ml_cell_get(funs, k), 'rval'), ml.get(ml.ml_cell_get(funs, ml.ml_add(k, 1)), 'lval')), 0))
        if ml.ml_bool(ml.ml_not(ml.isempty(r))):
            index = ml.ml_and(index, ml.ml_not(ml.ml_lt(ml.abs(ml.ml_sub(ml.max(r, ml.ml_empty(), 1), ml.ml_get(dom, ml.ml_add(k, 1)))), htol)))
        rk = NaNRow
        rk = ml.ml_set_cow(rk, ml.ml_get(dom, ml.ml_add(k, 1)), index)
        r = ml.ml_vertcat(r, rk)
    r = ml.sort(r, 1)
    r = ml.ml_set_cow(r, ml.ml_empty(), ml.all(ml.isnan(r), 2), ml.ML_COLON)
    return r

def parseInputs(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    rootsPref = ml.ml_empty()
    rootsPref = ml.struct('all', 0, 'recurse', 1, 'prune', 0, 'zeroFun', 1, 'jumpRoot', 1, 'breakRoot', 1, 'qz', 0, 'filter', ml.ml_empty())
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        rootsPref = ml.ml_setfield(rootsPref, 'jumpRoot', ml.false)
    recurseHasBeenSet = 0
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
        argin = ml.lower(ml.ml_cell_get(varargin, k))
        _switch_val = argin
        if ml.ml_switch_match(_switch_val, 'all'):
            rootsPref = ml.ml_setfield(rootsPref, 'all', 1)
            rootsPref = ml.ml_setfield(rootsPref, 'prune', 0)
            if ml.ml_bool(ml.ml_not(recurseHasBeenSet)):
                rootsPref = ml.ml_setfield(rootsPref, 'recurse', 0)
        elif ml.ml_switch_match(_switch_val, 'complex'):
            rootsPref = ml.ml_setfield(rootsPref, 'prune', 1)
            rootsPref = ml.ml_setfield(rootsPref, 'all', 1)
        elif ml.ml_switch_match(_switch_val, 'zerofun'):
            rootsPref = ml.ml_setfield(rootsPref, 'zeroFun', 1)
        elif ml.ml_switch_match(_switch_val, 'nozerofun'):
            rootsPref = ml.ml_setfield(rootsPref, 'zeroFun', 0)
        elif ml.ml_switch_match(_switch_val, 'jump'):
            rootsPref = ml.ml_setfield(rootsPref, 'jumpRoot', 1)
        elif ml.ml_switch_match(_switch_val, 'nojump'):
            rootsPref = ml.ml_setfield(rootsPref, 'jumpRoot', 0)
        elif ml.ml_switch_match(_switch_val, 'breaks'):
            rootsPref = ml.ml_setfield(rootsPref, 'breakRoot', 1)
        elif ml.ml_switch_match(_switch_val, 'nobreaks'):
            rootsPref = ml.ml_setfield(rootsPref, 'breakRoot', 0)
        elif ml.ml_switch_match(_switch_val, 'qz'):
            rootsPref = ml.ml_setfield(rootsPref, 'qz', 1)
        elif ml.ml_bool(ml.ml_eq(_switch_val, 'recursion')) or ml.ml_bool(ml.ml_eq(_switch_val, 'recurse')):
            rootsPref = ml.ml_setfield(rootsPref, 'recurse', 1)
            recurseHasBeenSet = 1
        elif ml.ml_bool(ml.ml_eq(_switch_val, 'norecursion')) or ml.ml_bool(ml.ml_eq(_switch_val, 'norecurse')):
            rootsPref = ml.ml_setfield(rootsPref, 'recurse', 0)
        else:
            ml.error('CHEBFUN:CHEBFUN:roots:parseInputs:UnknownOption', 'Unknown option in ROOTS.')
    return rootsPref

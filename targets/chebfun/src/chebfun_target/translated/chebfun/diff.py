"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(F: Any = _UNSET, n: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, n, dim) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        n = 1
    else:
        if ml.ml_bool(ml.ml_not(ml.isnumeric(n))):
            if ml.ml_bool(ml.isa(n, 'chebfun')):
                ml.error('CHEBFUN:CHEBFUN:diff:n', 'diff(F,G) no longer implemented.')
            ml.error('CHEBFUN:CHEBFUN:diff:n', 'Second argument must be an integer.')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool((ml.ml_bool(ml.isnumeric(dim)) and ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(dim, ml.ml_horzcat(1, 2))))))):
        ml.error('CHEBFUN:CHEBFUN:diff:dim', 'Dimension must either be 1 or 2.')
    if ml.ml_bool(ml.ml_ne(ml.round(n), n)):
        F = ml.ml_dispatch('fracDiff', F, n, dim)
        return F
    if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed'), ml.ml_eq(dim, 2))):
        F = diffFiniteDim(F, n)
    else:
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            F = ml.ml_set_cow(F, diffContinuousDim(ml.ml_get(F, k), n), k)
    return F

def diffFiniteDim(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.diff(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), n, 2), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
    else:
        numCols = ml.numel(f)
        if ml.ml_bool(ml.ml_le(numCols, n)):
            f = chebfun()
        else:
            for j in ml.ml_iter(ml.ml_colon(1, n)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(numCols, j))):
                    f = ml.ml_set_cow(f, ml.ml_sub(ml.ml_get(f, ml.ml_add(k, 1)), ml.ml_get(f, k)), k)
        f = ml.ml_get(f, ml.ml_colon(1, ml.ml_sub(numCols, n)))
    return f

def diffContinuousDim(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    funs = ml.ml_empty()
    pointValues = ml.ml_empty()
    def getDeltaMag() -> Any:
        deltaMag = ml.ml_empty()
        deltaMag = ml.zeros(ml.ml_add(numFuns, 1), numCols)
        for l in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(numFuns, 1))):
            jmp = ml.ml_sub(ml.get(ml.ml_cell_get(funs, ml.ml_add(l, 1)), 'lval'), ml.get(ml.ml_cell_get(funs, l), 'rval'))
            if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(jmp), deltaTol))):
                deltaMag = ml.ml_set_cow(deltaMag, jmp, ml.ml_add(l, 1), ml.ML_COLON)
        return deltaMag

    def makeDeltaFun(f: Any = _UNSET, deltaMag: Any = _UNSET) -> Any:
        data = ml.ml_empty()
        if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_get(deltaMag, ml.ML_COLON)), deltaTol))):
            if ml.ml_bool(ml.ml_gt(ml.size(deltaMag, 2), 1)):
                ml.warning('CHEBFUN:CHEBFUN:diff:diffContinuousDim:makeDeltaFun:array', 'No support here for array-valuedness at the moment.')
                deltaMag = ml.ml_vertcat(0, 0)
            data = ml.ml_setfield(data, 'domain', ml.ml_getfield(f, 'domain'))
            data = ml.ml_setfield(data, 'deltaMag', ml.ml_mrdivide(ml.ml_transpose(deltaMag), 2))
            data = ml.ml_setfield(data, 'deltaLoc', ml.ml_getfield(f, 'domain'))
            f = ml.ml_add(deltafun(0, data, pref), f)
        return f

    funs = ml.ml_getfield(f, 'funs')
    numFuns = ml.numel(funs)
    numCols = ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2)
    pref = chebfunpref()
    infVals = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(pref, 'enableDeltaFunctions'))):
        for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
            funs = ml.ml_cell_set(funs, ml.diff(ml.ml_cell_get(funs, k), n), k)
    else:
        deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            deltaMag = getDeltaMag()
            infVals = ml.ml_mtimes(ml.inf, deltaMag)
            for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
                funs = ml.ml_cell_set(funs, ml.diff(ml.ml_cell_get(funs, k)), k)
                funs = ml.ml_cell_set(funs, makeDeltaFun(ml.ml_cell_get(funs, k), ml.ml_get(deltaMag, ml.ml_colon(k, ml.ml_add(k, 1)), ml.ML_COLON)), k)
    pointValues = chebfun.getValuesAtBreakpoints(funs)
    I = ml.isinf(infVals)
    pointValues = ml.ml_set_cow(pointValues, ml.ml_get(infVals, I), I)
    f = ml.ml_setfield(f, 'funs', funs)
    f = ml.ml_setfield(f, 'pointValues', pointValues)
    return f

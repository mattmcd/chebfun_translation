"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def merge(f: Any = _UNSET, index: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, index, pref) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        mergedPts = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            ml.error('CHEBFUN:CHEBFUN:merge:quasi', 'MERGE does not support quasimatrices.')
        isTrans = ml.ml_getfield(f, 'isTransposed')
        if ml.ml_bool(isTrans):
            f = ml.ml_transpose(f)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            index = ml.ml_colon(2, ml.numel(ml.ml_getfield(f, 'funs')))
            pref = chebfunpref()
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool((ml.ml_bool(ml.isstruct(index)) or ml.ml_bool(ml.isa(index, 'chebfunpref')))):
                pref = chebfunpref(index)
                index = ml.ml_colon(2, ml.numel(ml.ml_getfield(f, 'funs')))
            else:
                pref = chebfunpref()
        _out_0, _out_1 = ml.ml_call_nargout(2, mergeColumn, f, index, pref)
        f = _out_0
        mergedPts = _out_1
        if ml.ml_bool(isTrans):
            f = ml.ml_setfield(f, 'isTransposed', ml.true)
        return ml.ml_return_n(_nargout, f, mergedPts)

def mergeColumn(f: Any = _UNSET, index: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if index is not _UNSET:
            index = ml.ml_copy(index)
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        mergedPts = ml.ml_empty()
        newFuns = ml.ml_empty()
        if ml.ml_bool(ml.isempty(index)):
            mergedPts = ml.ml_empty()
            return ml.ml_return_n(_nargout, f, mergedPts)
        elif ml.ml_bool(ml.ischar(index)):
            index = ml.ml_colon(2, ml.numel(ml.ml_getfield(f, 'funs')))
        else:
            index = ml.unique(index)
            index = ml.ml_set_cow(index, ml.ml_empty(), ml.ml_or(ml.ml_le(index, 1), ml.ml_gt(index, ml.numel(ml.ml_getfield(f, 'funs')))))
            if ml.ml_bool(ml.isempty(index)):
                mergedPts = ml.ml_empty()
                return ml.ml_return_n(_nargout, f, mergedPts)
        if ml.ml_bool(ml.ml_not(ml.ml_getfield(pref, 'splitting'))):
            maxn = ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'maxLength')
        else:
            maxn = ml.ml_getfield(ml.ml_getfield(pref, 'splitPrefs'), 'splitLength')
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'maxLength', maxn)
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        if ml.ml_bool(ml.ml_getfield(pref, 'splitting')):
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', ml.true)
            pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        vs = ml.ml_dispatch('vscale', f)
        hs = ml.ml_dispatch('hscale', f)
        pref = ml.ml_setfield(pref, 'chebfuneps', ml.max(ml.eps, ml.ml_getfield(pref, 'chebfuneps')))
        mergedPts = ml.ml_empty()
        oldPointVals = ml.ml_getfield(f, 'pointValues')
        oldDom = ml.ml_getfield(f, 'domain')
        oldFuns = ml.ml_getfield(f, 'funs')
        newPointVals = oldPointVals
        newDom = oldDom
        newFuns = oldFuns
        for k in ml.ml_iter(index):
            j = ml.find(ml.ml_eq(ml.ml_get(oldDom, k), newDom), 1, 'first')
            lengthPrevFun = ml.length(ml.ml_cell_get(newFuns, ml.ml_sub(j, 1)))
            lengthThisFun = ml.length(ml.ml_cell_get(newFuns, j))
            if ml.ml_bool(ml.ml_ge(ml.ml_add(lengthPrevFun, lengthThisFun), ml.ml_mtimes(1.2, maxn))):
                continue
            v = ml.ml_vertcat(ml.ml_get(oldPointVals, k, ml.ML_COLON), ml.get(ml.ml_cell_get(oldFuns, ml.ml_sub(k, 1)), 'rval'), ml.get(ml.ml_cell_get(oldFuns, k), 'lval'))
            jumps = ml.ml_rdivide(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ml_horzcat(1, 1), ml.ML_COLON), ml.ml_get(v, ml.ml_colon(2, 3), ml.ML_COLON)), ml.inf), vs)
            if ml.ml_bool((ml.ml_bool(ml.all(ml.ml_ge(jumps, ml.ml_mtimes(1e3, ml.ml_getfield(pref, 'chebfuneps'))))) or ml.ml_bool(ml.any(ml.isinf(ml.ml_get(v, ml.ML_COLON)))))):
                continue
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'merge', ml.ml_cell_get(newFuns, ml.ml_sub(j, 1)), ml.ml_cell_get(newFuns, j), vs, hs, pref)
            mergedFun = _out_0
            ishappy = _out_1
            if ml.ml_bool(ml.ml_not(ishappy)):
                continue
            mergedPts = ml.ml_horzcat(mergedPts, k)
            newFuns = ml.ml_cell_set(newFuns, mergedFun, ml.ml_sub(j, 1))
            newFuns = ml.ml_set_cow(newFuns, ml.ml_empty(), j)
            newDom = ml.ml_horzcat(ml.ml_get(newDom, ml.ml_colon(1, ml.ml_sub(j, 1))), ml.ml_get(newDom, ml.ml_colon(ml.ml_add(j, 1), ml.ml_end(newDom, 0, 1))))
            newPointVals = ml.ml_vertcat(ml.ml_get(newPointVals, ml.ml_colon(1, ml.ml_sub(j, 1)), ml.ML_COLON), ml.ml_get(newPointVals, ml.ml_colon(ml.ml_add(j, 1), ml.ml_end(newPointVals, 0, 2)), ml.ML_COLON))
        f = ml.ml_setfield(f, 'domain', newDom)
        f = ml.ml_setfield(f, 'funs', newFuns)
        f = ml.ml_setfield(f, 'pointValues', newPointVals)
        return ml.ml_return_n(_nargout, f, mergedPts)

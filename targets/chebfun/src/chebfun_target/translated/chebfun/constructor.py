"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(op: Any = _UNSET, dom: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if data is not _UNSET:
            data = ml.ml_copy(data)
        funs = ml.ml_empty()
        ends = ml.ml_empty()
        numIntervals = ml.ml_sub(ml.numel(dom), 1)
        data = ml.ml_setfield(data, 'hscale', ml.norm(dom, ml.inf))
        if ml.ml_bool(ml.isinf(ml.ml_getfield(data, 'hscale'))):
            data = ml.ml_setfield(data, 'hscale', 1)
        if ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'vscale'))):
            data = ml.ml_setfield(data, 'vscale', 0)
        if ml.ml_bool((ml.ml_bool(ml.iscell(op)) and ml.ml_bool(ml.ml_ne(ml.numel(op), numIntervals)))):
            ml.error('CHEBFUN:CHEBFUN:constructor:cellInput', ml.ml_horzcat('Number of cell elements in OP must match the number of ', 'intervals in DOMAIN.'))
        if ml.ml_bool(ml.ml_getfield(pref, 'splitting')):
            _out_0, _out_1 = ml.ml_call_nargout(2, constructorSplit, op, dom, data, pref)
            funs = _out_0
            ends = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, constructorNoSplit, op, dom, data, pref)
            funs = _out_0
            ends = _out_1
        return ml.ml_return_n(_nargout, funs, ends)

def constructorNoSplit(op: Any = _UNSET, domain: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if data is not _UNSET:
            data = ml.ml_copy(data)
        funs = ml.ml_empty()
        ends = ml.ml_empty()
        numIntervals = ml.ml_sub(ml.numel(domain), 1)
        ends = domain
        funs = ml.cell(1, numIntervals)
        warningThrown = ml.false
        singDetect = ml.ml_getfield(pref, 'blowup')
        exps = ml.ml_getfield(data, 'exponents')
        singTypes = ml.ml_getfield(data, 'singType')
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            endsk = ml.ml_get(ends, ml.ml_colon(k, ml.ml_add(k, 1)))
            if ml.ml_bool(ml.iscell(op)):
                opk = ml.ml_cell_get(op, k)
            else:
                opk = op
            if ml.ml_bool(singDetect):
                if ml.ml_bool(ml.ml_not(ml.isempty(exps))):
                    data = ml.ml_setfield(data, 'exponents', ml.ml_get(exps, ml.ml_colon(ml.ml_sub(ml.ml_mtimes(2, k), 1), ml.ml_mtimes(2, k))))
                if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(singTypes))) and ml.ml_bool(ml.ml_not(ml.ischar(singTypes))))):
                    data = ml.ml_setfield(data, 'singType', ml.ml_get(singTypes, ml.ml_colon(ml.ml_sub(ml.ml_mtimes(2, k), 1), ml.ml_mtimes(2, k))))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getFun, opk, endsk, data, pref)
            funs = ml.ml_cell_set(funs, _out_0, k)
            ishappy = _out_1
            data = ml.ml_setfield(data, 'vscale', _out_2)
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ishappy)) and ml.ml_bool(ml.ml_not(warningThrown)))):
                if ml.ml_bool(ml.strcmpi(ml.func2str(ml.ml_getfield(pref, 'tech')), 'trigtech')):
                    str_ = 'a non-trig representation'
                else:
                    str_ = "'splitting on'"
                ml.warning('CHEBFUN:CHEBFUN:constructor:notResolved', ml.ml_horzcat('Function not resolved using %d pts.', ' Have you tried ', str_, '?'), ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'maxLength'))
                warningThrown = ml.true
        return ml.ml_return_n(_nargout, funs, ends)

def constructorSplit(op: Any = _UNSET, dom: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if data is not _UNSET:
            data = ml.ml_copy(data)
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        funs = ml.ml_empty()
        ends = ml.ml_empty()
        diffEnds = ml.ml_empty()
        ishappy = ml.ml_empty()
        numIntervals = ml.ml_sub(ml.numel(dom), 1)
        ends = dom
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'maxLength', ml.ml_getfield(ml.ml_getfield(pref, 'splitPrefs'), 'splitLength'))
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', ml.true)
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        funs = ml.cell(1, numIntervals)
        ishappy = ml.ones(1, ml.ml_sub(ml.numel(ends), 1))
        singDetect = ml.ml_getfield(pref, 'blowup')
        exps = ml.ml_getfield(data, 'exponents')
        singTypes = ml.ml_getfield(data, 'singType')
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            if ml.ml_bool(ml.iscell(op)):
                opk = ml.ml_cell_get(op, k)
            else:
                opk = op
            if ml.ml_bool(singDetect):
                data = getSingInfo(exps, singTypes, ml.ml_colon(ml.ml_sub(ml.ml_mtimes(2, k), 1), ml.ml_mtimes(2, k)), data)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getFun, opk, ml.ml_get(ends, ml.ml_colon(k, ml.ml_add(k, 1))), data, pref)
            funs = ml.ml_cell_set(funs, _out_0, k)
            ishappy = ml.ml_set_cow(ishappy, _out_1, k)
            data = ml.ml_setfield(data, 'vscale', _out_2)
            if ml.ml_bool(ml.isinf(ml.ml_getfield(data, 'vscale'))):
                data = ml.ml_setfield(data, 'vscale', 0)
        sad = ml.ml_not(ishappy)
        while ml.ml_bool(ml.any(sad)):
            diffEnds = ml.diff(ends)
            diffEnds = ml.ml_set_cow(diffEnds, 0, ml.ml_not(sad))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, diffEnds)
            ignored = _out_0
            k = _out_1
            a = ml.ml_get(ends, k)
            b = ml.ml_get(ends, ml.ml_add(k, 1))
            if ml.ml_bool(ml.iscell(op)):
                opk = ml.ml_cell_get(op, k)
            else:
                opk = op
            edge = fun.detectEdge(ml.ml_cell_get(funs, k), opk, ml.ml_getfield(data, 'hscale'), ml.ml_getfield(data, 'vscale'), pref)
            if ml.ml_bool(singDetect):
                if ml.ml_bool(ml.ml_not(ml.isempty(exps))):
                    exps = ml.ml_horzcat(ml.ml_get(exps, ml.ml_colon(1, ml.ml_sub(ml.ml_mtimes(2, k), 1))), ml.zeros(1, 2), ml.ml_get(exps, ml.ml_colon(ml.ml_mtimes(2, k), ml.ml_end(exps, 0, 1))))
                if ml.ml_bool(ml.ml_not(ml.isempty(singTypes))):
                    singTypes = ml.ml_horzcat(ml.ml_get(singTypes, ml.ml_colon(1, ml.ml_sub(ml.ml_mtimes(2, k), 1))), ml.ml_get(singTypes, ml.ml_sub(ml.ml_mtimes(2, k), 1)), ml.ml_get(singTypes, ml.ml_mtimes(2, k)), ml.ml_get(singTypes, ml.ml_colon(ml.ml_mtimes(2, k), ml.ml_end(singTypes, 0, 1))))
            if ml.ml_bool(singDetect):
                data = getSingInfo(exps, singTypes, ml.ml_colon(ml.ml_sub(ml.ml_mtimes(2, k), 1), ml.ml_mtimes(2, k)), data)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getFun, opk, ml.ml_horzcat(a, edge), data, pref)
            childLeft = _out_0
            happyLeft = _out_1
            data = ml.ml_setfield(data, 'vscale', _out_2)
            if ml.ml_bool(singDetect):
                data = getSingInfo(exps, singTypes, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.ml_add(ml.ml_mtimes(2, k), 2)), data)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getFun, opk, ml.ml_horzcat(edge, b), data, pref)
            childRight = _out_0
            happyRight = _out_1
            data = ml.ml_setfield(data, 'vscale', _out_2)
            sad = ml.ml_horzcat(ml.ml_get(sad, ml.ml_colon(1, ml.ml_sub(k, 1))), ml.ml_not(happyLeft), ml.ml_not(happyRight), ml.ml_get(sad, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(sad, 0, 1))))
            funs = ml.ml_horzcat(ml.ml_get(funs, ml.ml_colon(1, ml.ml_sub(k, 1))), ml.ml_cell((childLeft, childRight)), ml.ml_get(funs, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(funs, 0, 1))))
            ends = ml.ml_horzcat(ml.ml_get(ends, ml.ml_colon(1, k)), edge, ml.ml_get(ends, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(ends, 0, 1))))
            if ml.ml_bool(ml.iscell(op)):
                op = ml.ml_horzcat(ml.ml_get(op, ml.ml_colon(1, k)), ml.ml_cell((opk,)), ml.ml_get(op, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(op, 0, 1))))
            len_ = ml.sum(ml.cellfun(ml.length, funs))
            if ml.ml_bool(ml.ml_gt(len_, ml.ml_getfield(ml.ml_getfield(pref, 'splitPrefs'), 'splitMaxLength'))):
                ml.warning('CHEBFUN:CHEBFUN:constructor:funNotResolved', 'Function not resolved using %d pts.', ml.sum(ml.cellfun(ml.length, funs)))
                return ml.ml_return_n(_nargout, funs, ends)
        return ml.ml_return_n(_nargout, funs, ends)

def getFun(op: Any = _UNSET, dom: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if data is not _UNSET:
            data = ml.ml_copy(data)
        g = ml.ml_empty()
        ishappy = ml.ml_empty()
        vscale = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.diff(dom), ml.ml_mtimes(ml.ml_mtimes(4, 1e-14), ml.ml_getfield(data, 'hscale')))) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            op = ml.ml_get(op, ml.mean(dom))
        data = ml.ml_setfield(data, 'domain', dom)
        g = fun.constructor(op, data, pref)
        ishappy = ml.get(g, 'ishappy')
        if ml.ml_bool(ishappy):
            vscale = ml.max(ml.ml_horzcat(ml.ml_getfield(data, 'vscale'), ml.get(g, 'vscale')))
        else:
            vscale = ml.ml_getfield(data, 'vscale')
        return ml.ml_return_n(_nargout, g, ishappy, vscale)

def getSingInfo(exps: Any = _UNSET, singTypes: Any = _UNSET, kk: Any = _UNSET, data: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool(ml.ml_not(ml.isempty(exps))):
        data = ml.ml_setfield(data, 'exponents', ml.ml_get(exps, kk))
    if ml.ml_bool(ml.ml_not(ml.isempty(singTypes))):
        data = ml.ml_setfield(data, 'singType', ml.ml_get(singTypes, kk))
    return data

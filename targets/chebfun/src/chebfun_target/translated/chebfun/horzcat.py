"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/horzcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def horzcat(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    empties = ml.cellfun(ml.isempty, varargin)
    if ml.ml_bool(ml.all(empties)):
        out = ml.ml_cell_get(varargin, 1)
        return out
    else:
        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), empties)
    if ml.ml_bool(ml.ml_eq(ml.numel(varargin), 1)):
        out = ml.ml_cell_get(varargin, 1)
        return out
    isCheb = ml.cellfun('isclass', varargin, 'chebfun')
    chebfun1 = ml.ml_cell_get(varargin, ml.find(isCheb, 1, 'first'))
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_get(chebfun1, 1), 'isTransposed'), ml.cellfun((lambda f: ml.double(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))), ml.ml_get(varargin, isCheb)))))):
        ml.error('CHEBFUN:CHEBFUN:horzcat:transpose', 'Dimensions of matrices being concatenated are not consistent. ')
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(chebfun1, 1), 'isTransposed')):
        args = ml.cellfun(ml.ml_transpose, varargin, 'UniformOutput', ml.false)
        out = ml.ml_ctranspose(ml.ml_vertcat(*ml.ml_cell_expand(args)))
        return out
    domain1 = ml.ml_getfield(chebfun1, 'domain')
    doubleLocs = ml.find(ml.ml_not(isCheb))
    for k in ml.ml_iter(doubleLocs):
        varargin = ml.ml_cell_set(varargin, chebfun(ml.ml_cell_get(varargin, k), domain1), k)
    numElements = ml.cellfun(ml.numel, varargin)
    if ml.ml_bool(ml.any(ml.ml_gt(numElements, 1))):
        args = ml.ml_cell()
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            args = ml.ml_horzcat(args, ml.num2cell(ml.ml_cell_get(varargin, k)))
        out = ml.ml_horzcat(*ml.ml_cell_expand(args))
        return out
    allDomainsCell = ml.cellfun((lambda f: ml.ml_getfield(f, 'domain')), varargin, 'UniformOutput', ml.false)
    domainEnds = ml.ml_get(ml.ml_cell_get(allDomainsCell, 1), ml.ml_horzcat(1, ml.ml_end(ml.ml_cell_get(allDomainsCell, 1), 0, 1)))
    if ml.ml_bool(ml.any(ml.cellfun((lambda domainEnds=domainEnds: (lambda d: ml.any(ml.ml_ne(ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1))), domainEnds))))(), allDomainsCell))):
        ml.error('CHEBFUN:CHEBFUN:horzcat:domains', 'Inconsistent domains.')
    differentBreakpoints = ml.false
    if ml.ml_bool(ml.any(ml.diff(ml.cellfun((lambda d: ml.length(d)), allDomainsCell)))):
        differentBreakpoints = ml.true
    else:
        tol = ml.max(ml.cellfun((lambda f: ml.ml_mtimes(ml.ml_dispatch('hscale', f), ml.eps)), varargin))
        if ml.ml_bool(ml.any(ml.cellfun((lambda domain1=domain1, tol=tol: (lambda d: ml.ml_gt(ml.any(ml.ml_sub(d, domain1)), tol)))(), allDomainsCell))):
            differentBreakpoints = ml.true
    isSingular = ml.any(ml.cellfun((lambda *_a: ml.ml_dispatch('issing', *_a)), varargin))
    isDelta = ml.any(ml.cellfun((lambda *_a: ml.ml_dispatch('isdelta', *_a)), varargin))
    isAllPeriodic = ml.all(ml.cellfun((lambda *_a: ml.ml_dispatch('isPeriodicTech', *_a)), varargin))
    isQuasiPeriodic = (ml.ml_bool(ml.any(ml.cellfun((lambda *_a: ml.ml_dispatch('isPeriodicTech', *_a)), varargin))) and ml.ml_bool(ml.ml_not(isAllPeriodic)))
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(differentBreakpoints) or ml.ml_bool(isSingular))) or ml.ml_bool(isDelta))) or ml.ml_bool(isQuasiPeriodic))):
        isArrayCheb = ml.cellfun((lambda f: (ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)))), varargin)
        if ml.ml_bool(ml.any(isArrayCheb)):
            args = ml.ml_cell()
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
                args = ml.ml_horzcat(args, ml.num2cell(ml.ml_cell_get(varargin, k)))
        else:
            args = varargin
        numCols = ml.numel(args)
        # command: clear out
        out = ml.ml_set_cow(out, chebfun(), 1, numCols)
        for k in ml.ml_iter(ml.ml_colon(1, numCols)):
            out = ml.ml_set_cow(out, ml.ml_cell_get(args, k), k)
    else:
        out = ml.ml_cell_get(varargin, 1)
        numInts = ml.ml_sub(ml.numel(ml.ml_getfield(out, 'domain')), 1)
        for k in ml.ml_iter(ml.ml_colon(1, numInts)):
            funs = ml.cellfun((lambda k=k: (lambda f: ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)))(), varargin, 'UniformOutput', ml.false)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(out, 'funs'), ml.ml_horzcat(*ml.ml_cell_expand(funs)), k)
            out = ml.ml_setfield(out, 'funs', _nested_tmp)
        imps = ml.cellfun((lambda f: ml.ml_getfield(f, 'pointValues')), varargin, 'UniformOutput', ml.false)
        out = ml.ml_setfield(out, 'pointValues', ml.cell2mat(imps))
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(N: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (N,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if N is not _UNSET:
        N = ml.ml_copy(N)
    out = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))))):
        ml.warning('CHEBFUN:CHEBOP:feval:deprecated', ml.ml_horzcat('FEVAL(N, DIM) or N(DIM) exists only to provide backwards\\n', 'compatibility with ATAP. The preferred method for visualizing a\\n', 'discretization of a linear CHEBOP is MATRIX(N, DIM). Note, however,\\n', 'that these may not give the same result due to changes in how\\n', 'CHEBOP discretizes differential operators.'))
        ml.warning('off', 'CHEBFUN:CHEBOP:feval:deprecated')
        throwBCwarning = ml.false
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))):
            N = ml.ml_setfield(N, 'lbc', ml.ml_empty())
            throwBCwarning = ml.true
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))):
            N = ml.ml_setfield(N, 'rbc', ml.ml_empty())
            throwBCwarning = ml.true
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'bc')))):
            N = ml.ml_setfield(N, 'bc', ml.ml_empty())
            throwBCwarning = ml.true
        if ml.ml_bool(throwBCwarning):
            ml.warning('CHEBFUN:CHEBOP:feval:BCs', 'Boundary conditions are not supported in FEVAL(N, DIM).')
        n = ml.ml_cell_get(varargin, 1)
        L = linop(N)
        pref = cheboppref()
        disc = ml.ml_getfield(pref, 'discretization')
        if ml.ml_bool((ml.ml_bool(ml.isa(disc, 'char')) and ml.ml_bool(ml.strcmpi(disc, 'values')))):
            pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
        elif ml.ml_bool((ml.ml_bool(ml.isa(disc, 'function_handle')) and ml.ml_bool(ml.ml_not(ml.isequal(disc, chebcolloc2))))):
            ml.error('CHEBFUN:CHEBOP:feval:notColloc2', ml.ml_horzcat('FEVAL(N, DIM) only supports CHEBCOLLOC2 discretizations.\\n', 'Use MATRIX(N, DIM) or change the discretization in CHEBOPPREF.'))
        A = ml.ml_dispatch('matrix', L, n, pref)
        d = ml.ml_getfield(L, 'diffOrder')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebtech1.chebpts, n)
        x1 = _out_0
        w1 = _out_2
        x2 = chebtech2.chebpts(n)
        x3 = chebtech2.chebpts(ml.ml_add(n, d))
        out = ml.ml_mtimes(ml.ml_mtimes(barymat(x2, x1, w1), A), barymat(x3, x2))
        return out
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 2))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'oldschool')))):
        out = ml.ml_dispatch('matrix', N, *(varargin[0] if varargin else ()))
        return out
    isChebMat = ml.cellfun((lambda u: ml.isa(u, 'chebmatrix')), varargin)
    if ml.ml_bool(ml.any(isChebMat)):
        args = ml.ml_cell()
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool(ml.ml_get(isChebMat, k)):
                args = ml.ml_horzcat(args, ml.ml_transpose(ml.ml_getfield(ml.ml_cell_get(varargin, k), 'blocks')))
            else:
                args = ml.ml_horzcat(args, ml.ml_get(varargin, k))
    else:
        args = varargin
    numberOfInputs = ml.nargin(N)
    if ml.ml_bool(ml.ml_eq(numberOfInputs, 0)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_eq(numberOfInputs, 1)):
        u = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool((ml.ml_bool(ml.isa(u, 'chebmatrix')) and ml.ml_bool(ml.ml_eq(ml.max(ml.size(u)), 1)))):
            u = ml.ml_cell_get(ml.ml_getfield(u, 'blocks', False), 1)
        out = ml.ml_get(ml.ml_getfield(N, 'op', False), u)
    elif ml.ml_bool(ml.ml_eq(numberOfInputs, 2)):
        if ml.ml_bool(ml.ml_eq(ml.numel(varargin), 1)):
            u = ml.ml_cell_get(varargin, 1)
            x = chebfun((lambda x: x), ml.ml_getfield(N, 'domain'))
            x = ml.repmat(x, 1, ml.size(u, 2))
        elif ml.ml_bool(ml.ml_eq(ml.numel(varargin), numberOfInputs)):
            x = ml.ml_cell_get(varargin, 1)
            u = ml.ml_cell_get(varargin, 2)
        else:
            ml.error('CHEBFUN:CHEBOP:feval:numInputs', 'Unexpected number of input arguments.')
        if ml.ml_bool((ml.ml_bool(ml.isa(u, 'chebmatrix')) and ml.ml_bool(ml.ml_eq(ml.max(ml.size(u)), 1)))):
            u = ml.ml_cell_get(ml.ml_getfield(u, 'blocks', False), 1)
        out = ml.ml_get(ml.ml_getfield(N, 'op', False), x, u)
    else:
        numCols = ml.max(ml.max(ml.cellfun((lambda v: ml.size(v, 2)), varargin)))
        isChebMat = ml.cellfun((lambda u: ml.isa(u, 'chebmatrix')), varargin)
        if ml.ml_bool(ml.any(isChebMat)):
            args = ml.ml_cell()
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
                if ml.ml_bool(ml.ml_get(isChebMat, k)):
                    args = ml.ml_horzcat(args, ml.ml_transpose(ml.ml_getfield(ml.ml_cell_get(varargin, k), 'blocks')))
                else:
                    args = ml.ml_horzcat(args, ml.ml_get(varargin, k))
            args = ml.ml_transpose(args)
        else:
            args = ml.ml_transpose(varargin)
        if ml.ml_bool(ml.ml_gt(numCols, 1)):
            out = ml.cell(1, numCols)
            for k in ml.ml_iter(ml.ml_colon(1, numCols)):
                out = ml.ml_cell_set(out, doEval(N, ml.ml_get(args, ml.ML_COLON, k)), k)
            out = ml.ml_horzcat(*ml.ml_cell_expand(out))
        else:
            out = doEval(N, args)
    if ml.ml_bool(ml.iscell(out)):
        out = ml.ml_vertcat(*ml.ml_cell_expand(out))
    return out

def doEval(N: Any = _UNSET, args: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    numberOfInputs = ml.nargin(N)
    if ml.ml_bool(ml.ml_eq(ml.numel(args), ml.ml_sub(numberOfInputs, 1))):
        x = chebfun((lambda x: x), ml.ml_getfield(N, 'domain'))
        args = ml.ml_vertcat(ml.ml_cell((x,)), args)
    out = ml.ml_get(ml.ml_getfield(N, 'op', False), ml.ml_cell_get(args, ml.ML_COLON))
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/linsolve.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def linsolve(L: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, f) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        u = ml.ml_empty()
        disc = ml.ml_empty()
        converged = ml.ml_empty()
        dimVals = ml.ml_empty()
        uOut = ml.ml_empty()
        prefs = ml.ml_empty()
        disc = ml.ml_empty()
        vscale = ml.zeros(1, ml.size(L, 2))
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(_nargin, 2))):
            item = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.isa(item, 'cheboppref')):
                prefs = item
            elif ml.ml_bool(ml.isa(item, 'opDiscretization')):
                disc = item
            elif ml.ml_bool(ml.isnumeric(item)):
                vscale = ml.ml_ctranspose(ml.ml_get(item, ml.ML_COLON))
            else:
                ml.error('CHEBFUN:LINOP:linsolve:badInput', 'Could not parse argument number %i.', ml.ml_add(j, 2))
        if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(L, 'domain'))))):
            ml.error('CHEBFUN:LINOP:linsolve:infDom', 'Unbounded domains are not supported.')
        if ml.ml_bool(ml.isa(f, 'chebfun')):
            f = chebmatrix(f)
        elif ml.ml_bool(ml.isnumeric(f)):
            f = chebmatrix(ml.mat2cell(f))
        if ml.ml_bool(ml.isempty(disc)):
            disc = ml.ml_get(ml.ml_getfield(prefs, 'discretization', False), L)
            dimVals = disc.dimensionValues(prefs)
            disc = ml.ml_setfield(disc, 'domain', domain.merge(ml.ml_getfield(disc, 'domain'), ml.ml_getfield(f, 'domain')))
            disc = ml.ml_setfield(disc, 'dimension', ml.repmat(ml.ml_get(dimVals, 1), 1, ml.ml_sub(ml.numel(ml.ml_getfield(disc, 'domain')), 1)))
            dimVals = ml.ml_set_cow(dimVals, ml.ml_empty(), 1)
        else:
            dimVals = disc.dimensionValues(prefs)
            dim1 = ml.max(ml.ml_getfield(disc, 'dimension'))
            dimVals = ml.ml_horzcat(dim1, ml.ml_get(dimVals, ml.ml_gt(dimVals, dim1)))
        if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'continuity'))):
            L = ml.ml_dispatch('deriveContinuity', L, ml.ml_getfield(disc, 'domain'))
            disc = ml.ml_setfield(disc, 'source', L)
        numInt = ml.ml_getfield(disc, 'numIntervals')
        isDone = ml.ml_false(1, numInt)
        isFun = ml.ml_dispatch('isFunVariable', L)
        for dim in ml.ml_iter(ml.ml_horzcat(dimVals, ml.inf)):
            if ml.ml_bool(ml.ml_dispatch('isFactored', disc)):
                A = ml.ml_empty()
                P = ml.speye(ml.ml_add(ml.ml_mtimes(ml.ml_getfield(disc, 'dimension'), ml.sum(isFun)), ml.sum(ml.ml_not(isFun))))
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'matrix', disc)
                A = _out_0
                P = _out_1
                if ml.ml_bool(ml.ml_ne(ml.size(A, 1), ml.size(A, 2))):
                    ml.warning('CHEBFUN:LINOP:linsolve:notSquare', ml.ml_horzcat('Operator may not have the correct number of boundary ', 'conditions.\\n', 'Matrix is not square. Problem may be ill-posed.'))
            b = ml.ml_dispatch('rhs', disc, f)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, disc, A, b)
            v = _out_0
            disc = _out_1
            v = ml.ml_mtimes(P, v)
            u = ml.ml_dispatch('partition', disc, v)
            if ml.ml_bool(ml.ml_eq(ml.numel(vscale), 1)):
                vscale = ml.repmat(vscale, 1, ml.length(isFun))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'testConvergence', disc, ml.ml_get(u, isFun), ml.ml_get(vscale, isFun), prefs)
            isDone = _out_0
            cutoff = _out_1
            vscale = _out_2
            if ml.ml_bool((ml.ml_bool(ml.all(isDone)) or ml.ml_bool(ml.isinf(dim)))):
                break
            else:
                _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(disc, 'dimension'), dim, ml.ml_not(isDone))
                disc = ml.ml_setfield(disc, 'dimension', _nested_tmp)
        converged = ml.true
        if ml.ml_bool(ml.ml_not(ml.all(isDone))):
            ml.warning('CHEBFUN:LINOP:linsolve:noConverge', 'Linear system solution may not have converged.')
            converged = ml.false
        values = ml.cat(2, ml.ml_cell_get(u, isFun))
        uOut = ml.cell(ml.size(values, 2), 1)
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(values, 2))):
            v = disc.toFunctionOut(ml.ml_get(values, ml.ML_COLON, k), cutoff)
            uOut = ml.ml_cell_set(uOut, v, k)
        u = ml.ml_set_cow(u, uOut, isFun)
        u = chebmatrix(u)
        return ml.ml_return_n(_nargout, u, disc, converged)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/svds.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def svds(A: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        D = ml.ml_empty()
        nrmU = ml.ml_empty()
        nrmV = ml.ml_empty()
        prefs = ml.ml_empty()
        superA = ml.ml_empty()
        superC = ml.ml_empty()
        k = ml.ml_empty()
        prefs = ml.ml_empty()
        bcType = ml.ml_empty()
        gotk = ml.false
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(_nargin, 1))):
            item = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.isa(item, 'cheboppref')):
                prefs = item
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(gotk)) and ml.ml_bool(ml.isnumeric(item)))) and ml.ml_bool(ml.ml_gt(item, 0)))) and ml.ml_bool(ml.ml_eq(item, ml.round(item))))):
                k = item
                gotk = ml.true
            elif ml.ml_bool(ml.isa(item, 'char')):
                bcType = item
            else:
                ml.error('Could not parse argument number %i.', ml.ml_add(j, 1))
        if ml.ml_bool(ml.isempty(prefs)):
            ml.error('CHEBFUN:LINOP:svds:prefs', 'A preference object is required.')
        if ml.ml_bool(ml.isempty(bcType)):
            ml.error('CHEBFUN:LINOP:svds:bcType', 'A bcType is required.')
        if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(A, 'domain'))))):
            ml.error('CHEBFUN:LINOP:eigs:infDom', 'Unbounded domains are not supported.')
        if ml.ml_bool((ml.ml_bool(ml.isempty(k)) or ml.ml_bool(ml.isnan(k)))):
            k = 6
        Astar = ml.ml_dispatch('linopAdjoint', A, bcType)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
        m = _out_0
        n = _out_1
        dom = ml.ml_getfield(A, 'domain')
        nm = ml.ml_add(n, m)
        superA = linop(ml.mat2cell(ml.zeros(nm), ml.ones(1, nm), ml.ones(1, nm)))
        z = chebfun(0, dom)
        for ii in ml.ml_iter(ml.ml_colon(1, nm)):
            for jj in ml.ml_iter(ml.ml_colon(1, nm)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(superA, 'blocks'), operatorBlock.mult(z, ml.ml_getfield(z, 'domain')), ii, jj)
                superA = ml.ml_setfield(superA, 'blocks', _nested_tmp)
        superA = ml.ml_setfield(superA, 'domain', ml.ml_getfield(A, 'domain'))
        for ii in ml.ml_iter(ml.ml_colon(1, m)):
            for jj in ml.ml_iter(ml.ml_colon(1, n)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(superA, 'blocks'), ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), ii, jj), ml.ml_add(n, ii), jj)
                superA = ml.ml_setfield(superA, 'blocks', _nested_tmp)
        for ii in ml.ml_iter(ml.ml_colon(1, n)):
            for jj in ml.ml_iter(ml.ml_colon(1, m)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(superA, 'blocks'), ml.ml_cell_get(ml.ml_getfield(Astar, 'blocks', False), ii, jj), ii, ml.ml_add(n, jj))
                superA = ml.ml_setfield(superA, 'blocks', _nested_tmp)
        C = ml.ml_getfield(A, 'constraint')
        Cstar = ml.ml_getfield(Astar, 'constraint')
        Cfuns = ml.ml_getfield(C, 'functional')
        nc = ml.size(Cfuns, 1)
        Csfuns = ml.ml_getfield(Cstar, 'functional')
        ncs = ml.size(Csfuns, 1)
        dor = ml.max(ml.max(ml.ml_getfield(A, 'diffOrder')))
        superC = ml.ml_setfield(superC, 'functional', ml.ml_empty())
        z = functionalBlock.zero(dom)
        for ii in ml.ml_iter(ml.ml_colon(1, nc)):
            row = ml.ml_empty()
            for jj in ml.ml_iter(ml.ml_colon(1, n)):
                row = ml.ml_horzcat(row, ml.ml_cell_get(Cfuns, ii, jj))
            for jj in ml.ml_iter(ml.ml_colon(1, m)):
                row = ml.ml_horzcat(row, z)
            superC = ml.ml_setfield(superC, 'functional', ml.ml_vertcat(ml.ml_getfield(superC, 'functional'), row))
        for ii in ml.ml_iter(ml.ml_colon(1, ncs)):
            row = ml.ml_empty()
            for jj in ml.ml_iter(ml.ml_colon(1, n)):
                row = ml.ml_horzcat(row, z)
            for jj in ml.ml_iter(ml.ml_colon(1, m)):
                row = ml.ml_horzcat(row, ml.ml_cell_get(Csfuns, ii, jj))
            superC = ml.ml_setfield(superC, 'functional', ml.ml_vertcat(ml.ml_getfield(superC, 'functional'), row))
        superC = ml.ml_setfield(superC, 'values', ml.zeros(ml.ml_mtimes(dor, nm), 1))
        superA = ml.ml_setfield(superA, 'constraint', superC)
        nulA = ml.ml_sub(ml.ml_mtimes(dor, n), nc)
        nsvals = ml.ml_sub(ml.ml_add(2, ml.ml_mtimes(2, k)), ml.abs(nulA))
        if ml.ml_bool(ml.strcmp(bcType, 'periodic')):
            prefs = ml.ml_setfield(prefs, 'discretization', trigcolloc)
        else:
            prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, superA, nsvals, 0, prefs, 'rayleigh')
        Q = _out_0
        D = _out_1
        if ml.ml_bool(ml.any(ml.ml_ne(ml.imag(ml.diag(D)), 0))):
            ml.error('CHEBFUN:LINOP:svds:real', 'Computed singular values are not strictly real.')
        D = ml.diag(D)
        D = ml.ml_set_cow(D, 0, ml.ml_lt(ml.abs(D), ml.ml_mtimes(ml.ml_getfield(prefs, 'bvpTol'), ml.max(ml.abs(D)))))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.ml_rdivide(1, D), 'descend')
        D = _out_0
        id = _out_1
        Q = ml.ml_get(Q, ml.ML_COLON, id)
        S = ml.diag(ml.ml_rdivide(1, ml.ml_get(D, ml.ml_colon(k, 1, ml.ml_neg(1)))))
        Q = ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(k, 1, ml.ml_neg(1)))
        V = ml.ml_get(Q, ml.ml_colon(1, n), ml.ML_COLON)
        nrmV = ml.sqrt(ml.diag(ml.ml_mtimes(ml.ml_ctranspose(V), V)))
        nrmV = ml.ml_set_cow(nrmV, 1, ml.ml_lt(nrmV, ml.ml_getfield(prefs, 'bvpTol')))
        V = ml.ml_mtimes(V, ml.diag(ml.ml_rdivide(1, nrmV)))
        U = ml.ml_get(Q, ml.ml_colon(ml.ml_add(n, 1), ml.ml_end(Q, 0, 2)), ml.ML_COLON)
        nrmU = ml.sqrt(ml.diag(ml.ml_mtimes(ml.ml_ctranspose(U), U)))
        nrmU = ml.ml_set_cow(nrmU, 1, ml.ml_lt(nrmU, ml.ml_getfield(prefs, 'bvpTol')))
        nrmU = ml.ml_rdivide(1, nrmU)
        U = ml.ml_mtimes(U, ml.diag(nrmU))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.diag(S),))
        elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
            varargout = ml.ml_cell((U, S, V))
        else:
            ml.error('CHEBFUN:LINOP:svds:outputs', 'SVDS requires one or three outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)

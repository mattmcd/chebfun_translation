"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/eigs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def eigs(A: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if A is not _UNSET:
            A = ml.ml_copy(A)
        varargout = ml.ml_cell()
        B = ml.ml_empty()
        discA = ml.ml_empty()
        discB = ml.ml_empty()
        lam1b = ml.ml_empty()
        u = ml.ml_empty()
        B = ml.ml_empty()
        k = ml.ml_empty()
        sigma = ml.ml_empty()
        prefs = ml.ml_empty()
        rayleigh = ml.false
        gotk = ml.false
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(_nargin, 1))):
            item = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.isa(item, 'linop')):
                B = item
            elif ml.ml_bool(ml.isa(item, 'cheboppref')):
                prefs = item
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(gotk)) and ml.ml_bool(ml.isnumeric(item)))) and ml.ml_bool(ml.ml_gt(item, 0)))) and ml.ml_bool(ml.ml_eq(item, ml.round(item))))):
                k = item
                gotk = ml.true
            elif ml.ml_bool(ml.strcmpi(item, 'rayleigh')):
                rayleigh = ml.true
            elif ml.ml_bool((ml.ml_bool(ml.ischar(item)) or ml.ml_bool(ml.isnumeric(item)))):
                sigma = item
            else:
                ml.error('Could not parse argument number %i.', ml.ml_add(j, 1))
        if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(A, 'domain'))))):
            ml.error('CHEBFUN:LINOP:eigs:infDom', 'Unbounded domains are not supported.')
        discType = ml.ml_getfield(prefs, 'discretization')
        ml.assert_(ml.ml_not(ml.ischar(discType)), 'CHEBFUN:LINOP:expm:discretization', 'pref.discretization must be a function handle, not a string.')
        if ml.ml_bool((ml.ml_bool(ml.isempty(k)) or ml.ml_bool(ml.isnan(k)))):
            k = 6
        m = ml.size(A, 2)
        if ml.ml_bool(ml.ml_ne(m, ml.size(A, 1))):
            ml.error('CHEBFUN:LINOP:eigs:notSquare', 'Block size must be square.')
        if ml.ml_bool(ml.ml_not(ml.isempty(B))):
            dom = domain.merge(ml.ml_getfield(A, 'domain'), ml.ml_getfield(B, 'domain'))
            A = ml.ml_setfield(A, 'domain', dom)
            B = ml.ml_setfield(B, 'domain', dom)
        if ml.ml_bool(ml.isa(discType, 'function_handle')):
            discA = ml.ml_get(discType, A)
            dimVals = discA.dimensionValues(prefs)
            discA = ml.ml_setfield(discA, 'dimension', ml.repmat(ml.ml_get(dimVals, 1), 1, ml.ml_sub(ml.numel(ml.ml_getfield(discA, 'domain')), 1)))
        else:
            discA = discType
            dimVals = ml.max(ml.ml_getfield(discA, 'dimension'))
        if ml.ml_bool(ml.ml_not(ml.isempty(B))):
            constructor = ml.str2func(ml.class_(discA))
            discB = ml.ml_get(constructor, B)
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_getfield(discB, 'source'), 'constraint')))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(discB, 'source'), 'constraint', ml.ml_empty())
                discB = ml.ml_setfield(discB, 'source', _nested_tmp)
                ml.warning('CHEBFUN:LINOP:eigs:constraints', 'Constraints on B are ignored.')
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_getfield(discB, 'source'), 'continuity')))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(discB, 'source'), 'continuity', ml.ml_empty())
                discB = ml.ml_setfield(discB, 'source', _nested_tmp)
                ml.warning('CHEBFUN:LINOP:eigs:continuity', 'Continuity conditions on B are ignored.')
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'merge', discA, discB)
            discA = _out_0
            discB = _out_1
        else:
            discB = ml.ml_empty()
        if ml.ml_bool(ml.isempty(ml.ml_getfield(A, 'continuity'))):
            discA = ml.ml_setfield(discA, 'source', ml.ml_dispatch('deriveContinuity', ml.ml_getfield(discA, 'source')))
        if ml.ml_bool(ml.strcmpi(sigma, 'SM')):
            sigma = 0
        numInts = ml.ml_getfield(discA, 'numIntervals')
        isFun = ml.ml_dispatch('isFunVariable', A)
        if ml.ml_bool(ml.isempty(sigma)):
            discA = ml.ml_setfield(discA, 'dimension', ml.ml_mtimes(33, ml.ones(1, numInts)))
            _out_0, _out_1 = ml.ml_call_nargout(2, getEigenvalues, discA, discB, 33, 0)
            V1 = _out_0
            D1 = _out_1
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(discA, 'dimension'), 65, ml.ML_COLON)
            discA = ml.ml_setfield(discA, 'dimension', _nested_tmp)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getEigenvalues, discA, discB, 33, 0)
            V2 = _out_0
            D2 = _out_1
            P = _out_2
            lam1 = ml.diag(D1)
            lam2 = ml.diag(D2)
            dif = ml.bsxfun(ml.ml_sub, ml.ml_transpose(lam1), lam2)
            delta = ml.min(ml.abs(dif))
            bigDel = ml.ml_gt(delta, ml.ml_mtimes(1e-12, ml.norm(lam1, ml.Inf)))
            lam1b = lam1
            lam1b = ml.ml_set_cow(lam1b, 0, bigDel)
            bigDel = ml.logical(ml.ml_add(ml.ml_gt(delta, ml.ml_mtimes(1e-3, ml.norm(lam1b, ml.inf))), bigDel))
            if ml.ml_bool(ml.all(bigDel)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, delta)
                ignored = _out_0
                idx = _out_1
                sigma = ml.ml_get(lam1, idx)
            else:
                U = ml.ml_dispatch('partition', discA, ml.ml_mtimes(P, V2))
                Z = 0
                for j in ml.ml_iter(ml.find(isFun)):
                    Z = ml.ml_add(Z, ml.ml_cell_get(U, j))
                z = ml.ml_dispatch('toFunctionOut', discA, Z)
                coeffs = ml.get(z, 'coeffs', 1)
                onenorm = 0
                for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(discA, 'numIntervals'))):
                    onenorm = ml.ml_add(onenorm, ml.ml_transpose(ml.sum(ml.abs(ml.ml_cell_get(coeffs, j)), 1)))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, onenorm)
                ignored = _out_0
                index = _out_1
                sigma = ml.ml_get(lam2, index)
        coeff = ml.ml_rdivide(1, ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(1, k))))
        for dim in ml.ml_iter(ml.ml_horzcat(dimVals, ml.NaN)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getEigenvalues, discA, discB, k, sigma)
            V = _out_0
            D = _out_1
            P = _out_2
            v = ml.ml_mtimes(V, ml.ml_get(coeff, ml.ml_colon(1, ml.size(V, 2))))
            u = ml.ml_dispatch('partition', discA, ml.ml_mtimes(P, v))
            vscale = ml.zeros(1, ml.sum(isFun))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'testConvergence', discA, ml.ml_get(u, isFun), vscale, prefs)
            isDone = _out_0
            cutoff = _out_1
            if ml.ml_bool(ml.all(isDone)):
                break
            elif ml.ml_bool(ml.ml_not(ml.isnan(dim))):
                _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(discA, 'dimension'), dim, ml.ml_not(isDone))
                discA = ml.ml_setfield(discA, 'dimension', _nested_tmp)
        if ml.ml_bool(ml.ml_not(isDone)):
            ml.warning('LINOP:EIGS:convergence', ml.ml_horzcat('Maximimum dimension reached. Solution may not have converged.\\n', 'Please see help cheboppref.maxDimension for more details.'))
        if ml.ml_bool(ml.ml_lt(ml.size(D, 1), k)):
            if ml.ml_bool(gotk):
                ml.warning('CHEBFUN:LINOP:eigs:rank', 'Input has finite rank, only %d eigenvalues returned.', ml.size(D, 1))
            k = ml.size(D, 1)
        d = ml.diag(D)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, d)
        d = _out_0
        idx = _out_1
        V = ml.ml_get(V, ml.ML_COLON, idx)
        D = ml.diag(d)
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            varargout = ml.ml_cell((ml.diag(D),))
        else:
            u = ml.ml_dispatch('mat2fun', discA, ml.ml_mtimes(P, V), cutoff)
            signMat = ml.ml_empty()
            nrmsq = ml.zeros(1, k)
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(u))):
                if ml.ml_bool(ml.ml_get(isFun, j)):
                    u = ml.ml_cell_set(u, ml.ml_dispatch('simplify', ml.ml_cell_get(u, j)), j)
                    if ml.ml_bool(ml.isempty(signMat)):
                        dom = domain(ml.ml_cell_get(u, j))
                        fevalPoint = ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(ml.diff(ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), 0.500023981))
                        fevalSigns = ml.sign(ml.real(ml.feval(ml.ml_cell_get(u, j), fevalPoint)))
                        signMat = ml.diag(ml.sign(ml.ml_add(fevalSigns, 0.1)))
                nrmsq = ml.ml_add(nrmsq, ml.sum(ml.ml_times(ml.ml_cell_get(u, j), ml.conj(ml.ml_cell_get(u, j))), 1))
            scale = ml.diag(ml.ml_rdivide(1, ml.sqrt(ml.ml_ctranspose(nrmsq))))
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(u))):
                u = ml.ml_cell_set(u, ml.ml_mtimes(ml.ml_mtimes(ml.ml_cell_get(u, j), scale), signMat), j)
            for j in ml.ml_iter(ml.ml_colon(1, ml.numel(u))):
                u = ml.ml_cell_set(u, ml.num2cell(ml.ml_cell_get(u, j)), j)
            u = chebmatrix(ml.ml_vertcat(*ml.ml_cell_expand(u)))
            if ml.ml_bool(rayleigh):
                _out_0, _out_1 = ml.ml_call_nargout(2, rayleighQI, A, B, u, D, prefs)
                u = _out_0
                D = _out_1
            varargout = ml.ml_cell((u, D))
        return ml.ml_unpack_varargout(varargout, _nargout)

def getEigenvalues(discA: Any = _UNSET, discB: Any = _UNSET, k: Any = _UNSET, sigma: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if discB is not _UNSET:
            discB = ml.ml_copy(discB)
        V = ml.ml_empty()
        D = ml.ml_empty()
        P = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'matrix', discA)
        PA = _out_0
        P = _out_1
        C = _out_2
        ignored = _out_3
        PS = _out_4
        if ml.ml_bool(ml.ml_not(ml.isempty(discB))):
            discB = ml.ml_setfield(discB, 'dimension', ml.ml_getfield(discA, 'dimension'))
            PB = ml.ml_dispatch('matrix', discB)
            PB = ml.ml_vertcat(ml.zeros(ml.size(C)), PB)
        else:
            PB = ml.ml_vertcat(ml.zeros(ml.size(C)), PS)
        if ml.ml_bool(ml.ml_le(ml.length(PA), 2000)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.full(PA), ml.full(PB))
            V = _out_0
            D = _out_1
            lam = ml.diag(D)
            lam = deflate(lam, ml.size(C, 1))
            idx = nearest(lam, sigma)
            idx = filter(idx, ml.ml_mtimes(P, V), k, discA)
            V = ml.ml_get(V, ml.ML_COLON, idx)
            D = ml.ml_get(D, idx, idx)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, PA, PB, k, sigma)
            V = _out_0
            D = _out_1
        return ml.ml_return_n(_nargout, V, D, P)

def deflate(lam: Any = _UNSET, m: Any = _UNSET) -> Any:
    if lam is not _UNSET:
        lam = ml.ml_copy(lam)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(lam), 'descend')
    junk = _out_0
    idx = _out_1
    lam = ml.ml_set_cow(lam, ml.inf, ml.ml_get(idx, ml.ml_colon(1, m)))
    return lam

def nearest(lam: Any = _UNSET, sigma: Any = _UNSET) -> Any:
    idx = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(sigma)):
        if ml.ml_bool(ml.isinf(sigma)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(lam), 'descend')
            junk = _out_0
            idx = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(ml.ml_sub(lam, sigma)), 'ascend')
            junk = _out_0
            idx = _out_1
    else:
        _switch_val = ml.upper(sigma)
        if ml.ml_switch_match(_switch_val, 'LR'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.real(lam), 'descend')
            junk = _out_0
            idx = _out_1
        elif ml.ml_switch_match(_switch_val, 'SR'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.real(lam), 'ascend')
            junk = _out_0
            idx = _out_1
        elif ml.ml_switch_match(_switch_val, 'LI'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.imag(lam), 'descend')
            junk = _out_0
            idx = _out_1
        elif ml.ml_switch_match(_switch_val, 'SI'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.imag(lam), 'ascend')
            junk = _out_0
            idx = _out_1
        elif ml.ml_switch_match(_switch_val, 'LM'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(lam), 'descend')
            junk = _out_0
            idx = _out_1
        elif ml.ml_switch_match(_switch_val, 'SM'):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(lam), 'ascend')
            junk = _out_0
            idx = _out_1
        else:
            ml.error('CHEBFUN:LINOP:eigs:sigma', "Unidentified input 'sigma'.")
    idx = ml.ml_set_cow(idx, ml.ml_empty(), ml.ml_not(ml.isfinite(ml.ml_get(lam, idx))))
    return idx

def filter(idx: Any = _UNSET, V: Any = _UNSET, k: Any = _UNSET, disc: Any = _UNSET) -> Any:
    keeper = ml.ml_empty()
    queue = ml.ml_empty()
    vcoeff = ml.ml_empty()
    vcoeffsq = ml.ml_empty()
    N = ml.min(ml.ml_getfield(disc, 'dimension'))
    k = ml.min(k, N)
    queue = ml.ml_colon(1, ml.min(k, ml.length(idx)))
    keeper = ml.ml_false(ml.size(idx))
    keeper = ml.ml_set_cow(keeper, ml.true, queue)
    tenPercent = ml.ceil(ml.ml_mrdivide(N, 10))
    iif10 = ml.ml_colon(1, tenPercent)
    ii90 = ml.ml_colon(tenPercent, N)
    ii10 = ml.ml_colon(ml.ml_sub(N, tenPercent), N)
    isFun = ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'isFunVariable')
    while ml.ml_bool(ml.ml_not(ml.isempty(queue))):
        j = ml.ml_get(queue, 1)
        vcoeff = ml.ml_dispatch('mat2poly', disc, ml.ml_get(V, ml.ML_COLON, ml.ml_get(idx, j)))
        vcoeff = ml.ml_get(vcoeff, isFun)
        vcoeffsq = 0
        for i in ml.ml_iter(ml.ml_colon(1, ml.numel(vcoeff))):
            for q in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(vcoeff, i)))):
                _nested_tmp = ml.ml_cell_set(ml.ml_cell_get(vcoeff, i), ml.flipud(ml.ml_cell_get(ml.ml_cell_get(vcoeff, i), q)), q)
                vcoeff = ml.ml_cell_set(vcoeff, _nested_tmp, i)
                newcoeff2 = ml.ml_times(ml.ml_cell_get(ml.ml_cell_get(vcoeff, i), q), ml.conj(ml.ml_cell_get(ml.ml_cell_get(vcoeff, i), q)))
                lnc2 = ml.length(newcoeff2)
                lvcs = ml.length(vcoeffsq)
                if ml.ml_bool(ml.ml_gt(lnc2, lvcs)):
                    vcoeffsq = ml.ml_vertcat(ml.zeros(ml.ml_sub(lnc2, lvcs), 1), vcoeffsq)
                    lvcs = ml.length(vcoeffsq)
                rows = ml.ml_colon(ml.ml_add(ml.ml_sub(lvcs, lnc2), 1), lvcs)
                vcoeffsq = ml.ml_set_cow(vcoeffsq, ml.ml_add(ml.ml_get(vcoeffsq, rows), newcoeff2), rows)
        vcoeff = ml.sqrt(ml.flipud(ml.sum(vcoeffsq, 2)))
        norm90 = ml.norm(ml.ml_get(vcoeff, ii90))
        norm10 = ml.norm(ml.ml_get(vcoeff, ii10))
        normFirst10 = ml.norm(ml.ml_get(vcoeff, iif10))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(norm10, ml.ml_mtimes(0.5, norm90))) and ml.ml_bool(ml.ml_gt(norm90, ml.ml_mtimes(1e-8, normFirst10))))):
            keeper = ml.ml_set_cow(keeper, ml.false, j)
            if ml.ml_bool(ml.ml_lt(ml.ml_get(queue, ml.ml_end(queue, 0, 1)), ml.length(idx))):
                m = ml.ml_add(ml.ml_get(queue, ml.ml_end(queue, 0, 1)), 1)
                keeper = ml.ml_set_cow(keeper, ml.true, m)
                queue = ml.ml_vertcat(ml.ml_get(queue, ml.ML_COLON), m)
        queue = ml.ml_set_cow(queue, ml.ml_empty(), 1)
    idx = ml.ml_get(idx, keeper)
    return idx

def rayleighQI(A: Any = _UNSET, B: Any = _UNSET, u: Any = _UNSET, D: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if B is not _UNSET:
            B = ml.ml_copy(B)
        if u is not _UNSET:
            u = ml.ml_copy(u)
        L = ml.ml_empty()
        if ml.ml_bool(ml.isempty(B)):
            B = ml.ml_mtimes(0, A)
            I = operatorBlock.eye(ml.ml_getfield(A, 'domain'))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(B, 1))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(B, 'blocks'), I, ii, ii)
                B = ml.ml_setfield(B, 'blocks', _nested_tmp)
        B = linop(B)
        d = ml.diag(D)
        for ii in ml.ml_iter(ml.ml_colon(1, ml.length(d))):
            lam = ml.ml_get(d, ii)
            L = linop(ml.ml_sub(A, ml.ml_mtimes(lam, B)))
            L = ml.ml_setfield(L, 'constraint', ml.ml_getfield(A, 'constraint'))
            rhs = ml.ml_mtimes(B, ml.ml_get(u, ml.ML_COLON, ii))
            v = ml.linsolve(L, rhs, prefs)
            u = ml.ml_set_cow(u, ml.ml_mrdivide(v, ml.norm(v)), ml.ML_COLON, ii)
        d = ml.ml_rdivide(ml.diag(ml.ml_mtimes(ml.ml_ctranspose(u), ml.ml_mtimes(A, u))), ml.diag(ml.ml_mtimes(ml.ml_ctranspose(u), ml.ml_mtimes(B, u))))
        D = ml.diag(d)
        return ml.ml_return_n(_nargout, u, D)

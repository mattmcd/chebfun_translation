"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/trigratinterp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigratinterp(fk: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        residues = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8, _out_9 = ml.ml_call_nargout(10, parseInputs, fk, m, n, *(varargin[0] if varargin else ()))
        dom = _out_0
        fk = _out_1
        m = _out_2
        n = _out_3
        th = _out_5
        th_type = _out_6
        robustness_flag = _out_7
        interpolation_flag = _out_8
        tol = _out_9
        ts = ml.ml_mtimes(tol, ml.norm(fk, ml.inf))
        _out_0, _out_1 = ml.ml_call_nargout(2, checkSymmetries, fk, th, th_type, ts)
        fEven = _out_0
        fOdd = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trig_rat_interp, fk, m, n, th, fEven, fOdd, robustness_flag, interpolation_flag, ts)
        ac = _out_0
        bc = _out_1
        mu = ml.ml_mrdivide(ml.ml_sub(ml.length(ac), 1), 2)
        nu = ml.ml_mrdivide(ml.ml_sub(ml.length(bc), 1), 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructTrigRatApprox, ac, bc, dom, ts)
        p = _out_0
        q = _out_1
        r = _out_2
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(n, 0)) or ml.ml_bool(ml.ml_eq(nu, 0)))):
            p = ml.ml_rdivide(p, q)
            q = ml.ml_rdivide(q, q)
        poles = ml.ml_empty()
        residues = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(_nargout, 5)):
            if ml.ml_bool(ml.ml_gt(_nargout, 6)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'residue', p, q)
                residues = _out_0
                poles = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, poles)
                poles = _out_0
                ind = _out_1
                residues = ml.ml_get(residues, ind)
                for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(poles), 1))):
                    if ml.ml_bool(ml.ml_eq(ml.ml_get(poles, ml.ml_add(j, 1)), ml.ml_get(poles, j))):
                        residues = ml.ml_set_cow(residues, ml.ml_get(residues, j), ml.ml_add(j, 1))
            else:
                poles = ml.roots(q, 'all')
        outArgs = ml.ml_cell((p, q, r, mu, nu, poles, residues))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, r, 1)
        elif ml.ml_bool(ml.ml_le(_nargout, 7)):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), ml.ml_cell_get, outArgs, ml.ml_colon(1, _nargout)), _cell_idx)
        else:
            ml.error('CHEBFUN:CHEBFUN:ratinterp:nargout', 'Incorrect number of output arguments.')
        return ml.ml_unpack_varargout(varargout, _nargout)

def parseInputs(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        fk = ml.ml_empty()
        NN = ml.ml_empty()
        xi = ml.ml_empty()
        xi_type = ml.ml_empty()
        robustness_flag = ml.ml_empty()
        interpolation_flag = ml.ml_empty()
        tol = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            ml.error('CHEBFUN:trigratinterp:tooFewArgs', 'Not enough input arguments.')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(m, 0)) or ml.ml_bool(ml.ml_lt(n, 0)))) or ml.ml_bool(ml.ml_ne(m, ml.round(m))))) or ml.ml_bool(ml.ml_ne(n, ml.round(n))))):
            ml.error('CHEBFUN:trigratinterp:integers', 'M and N must be non-negative integers.')
        if ml.ml_bool((ml.ml_bool(ml.isfloat(f)) or ml.ml_bool(ml.isa(f, 'function_handle')))):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        elif ml.ml_bool(ml.isa(f, 'chebfun')):
            dom = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
        else:
            ml.error('CHEBFUN:trigratinterp:parseInput', 'Can not recognize the input function F.')
        if ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            domStrIndex = ml.find(ml.strcmpi('dom', varargin))
            if ml.ml_bool(ml.ml_not(ml.isempty(domStrIndex))):
                dom = ml.ml_cell_get(varargin, ml.ml_add(domStrIndex, 1))
                if ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.any(ml.ml_ne(dom, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))))))):
                    ml.error('CHEBFUN:trigratinterp:npoints', 'F has different domain from the one passed')
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(domStrIndex, ml.ml_add(domStrIndex, 1)))
        if ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            NN = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool((ml.ml_bool(ml.isfloat(NN)) and ml.ml_bool(ml.ml_eq(ml.length(NN), 1)))):
                if ml.ml_bool(ml.ml_eq(ml.rem(NN, 2), 0)):
                    ml.warning('CHEBFUN:trigratinterp:npoints', 'Number of points should be odd.')
                if ml.ml_bool(ml.ml_lt(NN, ml.ml_add(ml.ml_mtimes(2, ml.ml_add(m, n)), 1))):
                    ml.error('CHEBFUN:trigratinterp:npoints', 'NN must be >= 2*(M+N)+1.')
            elif ml.ml_bool(ml.isempty(NN)):
                NN = ml.ml_add(ml.ml_mtimes(2, ml.ml_add(m, n)), 1)
            else:
                ml.error('CHEBFUN:trigratinterp:npoints', 'Can not recognize NN.')
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        else:
            NN = ml.ml_add(ml.ml_mtimes(2, ml.ml_add(m, n)), 1)
        if ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            xi = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool((ml.ml_bool(ml.strncmpi('equi', xi, 4)) or ml.ml_bool(ml.isempty(xi)))):
                xi_type = 'equi'
                xi = trigpts(NN, dom)
            elif ml.ml_bool((ml.ml_bool(ml.isfloat(xi)) and ml.ml_bool(ml.ml_eq(ml.min(ml.size(xi)), 1)))):
                NN = ml.length(xi)
                xi_type = 'arbi'
            else:
                ml.error('CHEBFUN:trigratinterp:xi', 'Can not parse points XI.')
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        else:
            xi_type = 'equi'
            xi = trigpts(NN, dom)
        if ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            tol = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool((ml.ml_bool(ml.all(ml.ml_lt(tol, 0))) or ml.ml_bool(ml.all(ml.ml_ne(ml.size(tol), ml.ml_horzcat(1, 1)))))):
                ml.error('CHEBFUN:trigratinterp:tol', 'tol must be a positive number.')
        else:
            tol = 1e-14
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfloat(dom))) or ml.ml_bool(ml.ml_not(ml.isequal(ml.size(dom), ml.ml_horzcat(1, 2)))))):
            ml.error('CHEBFUN:trigratinterp:badDom1', 'Domain should be a 1 x 2 row vector of endpoints.')
        if ml.ml_bool(ml.ml_le(ml.diff(dom), 0)):
            ml.error('CHEBFUN:trigratinterp:badDom2', 'Invalid domain.')
        xi = ml.sort(xi)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.min(xi), ml.ml_get(dom, 1))) or ml.ml_bool(ml.ml_gt(ml.max(xi), ml.ml_get(dom, 2))))):
            ml.error('CHEBFUN:trigratinterp:domXI', 'Input vector XI must be within the domain.')
        if ml.ml_bool(ml.ml_eq(ml.rem(ml.length(xi), 2), 0)):
            ml.warning('CHEBFUN:trigratinterp:evenNumberOfPoints', 'Input vector XI does not have odd number of points.')
        if ml.ml_bool(ml.ml_not(ml.isreal(xi))):
            ml.error('CHEBFUN:trigratinterp:realXI', 'Input vector XI must be real.')
        if ml.ml_bool(ml.isfloat(f)):
            fk = f
        else:
            fk = ml.ml_get(f, xi)
        if ml.ml_bool(ml.ml_ne(ml.length(fk), NN)):
            ml.error('CHEBFUN:trigratinterp:lengthF', 'Input vector F does not have the correct length.')
        xi = ml.ml_mrdivide(ml.ml_mtimes(2.0, ml.ml_sub(xi, ml.ml_mtimes(0.5, ml.sum(dom)))), ml.diff(dom))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.min(xi), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.max(xi), 1)))):
            ml.error('CHEBFUN:trigratinterp:duplicate', 'Periodic interval cannot have both -1 and 1 as points of interpolation.')
        if ml.ml_bool(ml.ml_eq(tol, 0)):
            robustness_flag = ml.false
        else:
            robustness_flag = ml.true
        interpolation_flag = ml.false
        if ml.ml_bool(ml.ml_eq(NN, ml.ml_add(ml.ml_mtimes(2, ml.ml_add(m, n)), 1))):
            interpolation_flag = ml.true
        return ml.ml_return_n(_nargout, dom, fk, m, n, NN, xi, xi_type, robustness_flag, interpolation_flag, tol)

def checkSymmetries(f: Any = _UNSET, xi: Any = _UNSET, xi_type: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        fEven = ml.ml_empty()
        fOdd = ml.ml_empty()
        fEven = ml.false
        fOdd = ml.false
        N = ml.length(xi)
        if ml.ml_bool(ml.strncmpi(xi_type, 'equi', 4)):
            if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                M = ml.floor(ml.ml_mrdivide(N, 2))
                fl = ml.ml_get(f, ml.ml_colon(2, ml.ml_add(M, 1)))
                fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(M, 2), ml.ml_neg(1)))
            else:
                M = ml.ml_mrdivide(N, 2)
                fl = ml.ml_get(f, ml.ml_colon(2, ml.ml_add(M, 1)))
                fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(M, 1), ml.ml_neg(1)))
            fEven = ml.ml_lt(ml.norm(ml.ml_sub(fl, fr), ml.inf), tol)
            fOdd = ml.ml_lt(ml.norm(ml.ml_add(fl, fr), ml.inf), tol)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, xi)
            xi = _out_0
            idx = _out_1
            f = ml.ml_get(f, idx)
            if ml.ml_bool(ml.ml_eq(ml.ml_get(xi, 1), ml.ml_neg(1))):
                if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                    M = ml.floor(ml.ml_mrdivide(N, 2))
                    xl = ml.ml_get(xi, ml.ml_colon(2, ml.ml_add(M, 1)))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_end(xi, 0, 1), ml.ml_add(M, 2), ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(2, ml.ml_add(M, 1)))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(M, 2), ml.ml_neg(1)))
                else:
                    M = ml.ml_mrdivide(N, 2)
                    xl = ml.ml_get(xi, ml.ml_colon(2, ml.ml_add(M, 1)))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_end(xi, 0, 1), ml.ml_add(M, 1), ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(2, ml.ml_add(M, 1)))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(M, 1), ml.ml_neg(1)))
            elif ml.ml_bool(ml.ml_eq(ml.ml_get(xi, ml.ml_end(xi, 0, 1)), 1)):
                if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                    M = ml.floor(ml.ml_mrdivide(N, 2))
                    xl = ml.ml_get(xi, ml.ml_colon(1, M))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_sub(ml.ml_end(xi, 0, 1), 1), ml.ml_add(M, 1), ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(1, M))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_sub(ml.ml_end(f, 0, 1), 1), ml.ml_add(M, 1), ml.ml_neg(1)))
                else:
                    M = ml.ml_mrdivide(N, 2)
                    xl = ml.ml_get(xi, ml.ml_colon(1, M))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_sub(ml.ml_end(xi, 0, 1), 1), M, ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(1, M))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_sub(ml.ml_end(f, 0, 1), 1), M, ml.ml_neg(1)))
            else:
                if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                    M = ml.ceil(ml.ml_mrdivide(N, 2))
                    xl = ml.ml_get(xi, ml.ml_colon(1, M))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_end(xi, 0, 1), M, ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(1, M))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), M, ml.ml_neg(1)))
                else:
                    M = ml.ml_mrdivide(N, 2)
                    xl = ml.ml_get(xi, ml.ml_colon(1, M))
                    xr = ml.ml_get(xi, ml.ml_colon(ml.ml_end(xi, 0, 1), ml.ml_add(M, 1), ml.ml_neg(1)))
                    fl = ml.ml_get(f, ml.ml_colon(1, M))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(M, 1), ml.ml_neg(1)))
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(xl, xr), ml.inf), tol)):
                fEven = ml.ml_lt(ml.norm(ml.ml_sub(fl, fr), ml.inf), tol)
                fOdd = ml.ml_lt(ml.norm(ml.ml_add(fl, fr), ml.inf), tol)
        return ml.ml_return_n(_nargout, fEven, fOdd)

def construct_matrices(th: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, T: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        Q = ml.ml_empty()
        P = ml.zeros(ml.length(th), ml.ml_add(ml.ml_mtimes(2, m), 1))
        Q = ml.zeros(ml.length(th), ml.ml_add(ml.ml_mtimes(2, n), 1))
        P = ml.ml_set_cow(P, ml.ones(ml.length(th), 1), ml.ML_COLON, 1)
        for j in ml.ml_iter(ml.ml_colon(1, m)):
            P = ml.ml_set_cow(P, ml.sin(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_mtimes(2, j))
            P = ml.ml_set_cow(P, ml.cos(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(2, j), 1))
        Q = ml.ml_set_cow(Q, ml.ones(ml.length(th), 1), ml.ML_COLON, 1)
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            Q = ml.ml_set_cow(Q, ml.sin(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_mtimes(2, j))
            Q = ml.ml_set_cow(Q, ml.cos(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(2, j), 1))
        return ml.ml_return_n(_nargout, P, Q)

def getCoeffs(V: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, fEven: Any = _UNSET, fOdd: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ac = ml.ml_empty()
        bc = ml.ml_empty()
        tmp = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(fEven) or ml.ml_bool(fOdd))):
            if ml.ml_bool(fEven):
                a = ml.ml_get(V, ml.ml_colon(1, ml.ml_add(m, 1)), ml.ml_end(V, 1, 2))
                b = ml.ml_get(V, ml.ml_colon(ml.ml_add(m, 2), ml.ml_end(V, 0, 2)), ml.ml_end(V, 1, 2))
                tmp = ml.zeros(ml.ml_add(ml.ml_mtimes(2, m), 1), 1)
                tmp = ml.ml_set_cow(tmp, a, ml.ml_colon(1, ml.ml_end(tmp, 0, 1), 2))
                a = tmp
                tmp = ml.zeros(ml.ml_add(ml.ml_mtimes(2, n), 1), 1)
                tmp = ml.ml_set_cow(tmp, b, ml.ml_colon(1, ml.ml_end(tmp, 0, 1), 2))
                b = tmp
            elif ml.ml_bool(fOdd):
                a = ml.ml_get(V, ml.ml_colon(1, m), ml.ml_end(V, 1, 2))
                b = ml.ml_get(V, ml.ml_colon(ml.ml_add(m, 1), ml.ml_end(V, 0, 2)), ml.ml_end(V, 1, 2))
                tmp = ml.zeros(ml.ml_add(ml.ml_mtimes(2, m), 1), 1)
                tmp = ml.ml_set_cow(tmp, a, ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))
                a = tmp
                tmp = ml.zeros(ml.ml_add(ml.ml_mtimes(2, n), 1), 1)
                tmp = ml.ml_set_cow(tmp, b, ml.ml_colon(1, ml.ml_end(tmp, 0, 1), 2))
                b = tmp
        else:
            a = ml.ml_get(V, ml.ml_colon(1, ml.ml_add(ml.ml_mtimes(2, m), 1)), ml.ml_end(V, 1, 2))
            b = ml.ml_get(V, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, m), 2), ml.ml_end(V, 0, 2)), ml.ml_end(V, 1, 2))
        ac = sincosine_to_exponential(a)
        bc = sincosine_to_exponential(b)
        return ml.ml_return_n(_nargout, ac, bc)

def trig_rat_interp(fk: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, th: Any = _UNSET, fEven: Any = _UNSET, fOdd: Any = _UNSET, robustness_flag: Any = _UNSET, interpolation_flag: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ac = ml.ml_empty()
        bc = ml.ml_empty()
        s = ml.ml_empty()
        stdDomain = ml.ml_horzcat(ml.ml_neg(1), 1)
        fEven = 0
        fOdd = 0
        T = ml.ml_sub(ml.ml_get(stdDomain, ml.ml_end(stdDomain, 0, 1)), ml.ml_get(stdDomain, 1))
        while ml.ml_bool(1):
            _out_0, _out_1 = ml.ml_call_nargout(2, construct_matrices, th, m, n, T)
            P = _out_0
            Q = _out_1
            N = ml.ml_add(m, n)
            if ml.ml_bool((ml.ml_bool(fEven) and ml.ml_bool(interpolation_flag))):
                th = ml.ml_get(th, ml.ml_colon(1, ml.ml_add(N, 1)))
                fk = ml.ml_get(fk, ml.ml_colon(1, ml.ml_add(N, 1)))
                P = ml.ml_get(P, ml.ml_colon(1, ml.ml_add(N, 1)), ml.ml_colon(1, ml.ml_end(P, 1, 2), 2))
                Q = ml.ml_get(Q, ml.ml_colon(1, ml.ml_add(N, 1)), ml.ml_colon(1, ml.ml_end(Q, 1, 2), 2))
            elif ml.ml_bool((ml.ml_bool(fOdd) and ml.ml_bool(interpolation_flag))):
                th = ml.ml_get(th, ml.ml_colon(1, N))
                fk = ml.ml_get(fk, ml.ml_colon(1, N))
                P = ml.ml_get(P, ml.ml_colon(1, N), ml.ml_colon(2, ml.ml_end(P, 1, 2), 2))
                Q = ml.ml_get(Q, ml.ml_colon(1, N), ml.ml_colon(1, ml.ml_end(Q, 1, 2), 2))
            D = ml.diag(fk)
            sysMat = ml.ml_horzcat(P, ml.ml_mtimes(ml.ml_neg(D), Q))
            sysMat = ml.ml_mtimes(ml.diag(ml.ml_rdivide(1, ml.max(ml.abs(fk), 1))), sysMat)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, sysMat)
            S = _out_1
            V = _out_2
            _out_0, _out_1 = ml.ml_call_nargout(2, getCoeffs, V, m, n, fEven, fOdd)
            ac = _out_0
            bc = _out_1
            ac = chopCoeffs(ac, tol)
            bc = chopCoeffs(bc, tol)
            s = ml.diag(S)
            m = ml.min(ml.ml_horzcat(ml.ml_mrdivide(ml.ml_sub(ml.length(ac), 1), 2), m))
            n_big_sing_vals = ml.find(ml.ml_gt(ml.abs(s), tol), 1, 'last')
            n_small_sing_vals = ml.ml_sub(ml.length(s), n_big_sing_vals)
            if ml.ml_bool((ml.ml_bool(fEven) or ml.ml_bool(fOdd))):
                if ml.ml_bool((ml.ml_bool(ml.ml_lt(n_small_sing_vals, 2)) or ml.ml_bool(ml.ml_not(robustness_flag)))):
                    break
                else:
                    reduction = n_small_sing_vals
            elif ml.ml_bool((ml.ml_bool(ml.ml_lt(n_small_sing_vals, 2)) or ml.ml_bool(ml.ml_not(robustness_flag)))):
                break
            else:
                reduction = ml.floor(ml.ml_mrdivide(n_small_sing_vals, 2))
            n_new = ml.ml_sub(n, reduction)
            if ml.ml_bool(ml.ml_ge(n_new, 0)):
                n = n_new
        return ml.ml_return_n(_nargout, ac, bc, s)

def constructTrigRatApprox(ac: Any = _UNSET, bc: Any = _UNSET, dom: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        stdDomain = ml.ml_horzcat(ml.ml_neg(1), 1)
        p = chebfun(ac, 'coeffs', 'trig')
        q = chebfun(bc, 'coeffs', 'trig')
        if ml.ml_bool(ml.any(ml.ml_ne(dom, stdDomain))):
            p = ml.ml_dispatch('newDomain', p, dom)
            q = ml.ml_dispatch('newDomain', q, dom)
        r = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.ml_get(p, x), ml.ml_get(q, x))))()
        return ml.ml_return_n(_nargout, p, q, r)

def chopCoeffs(a: Any = _UNSET, tol: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    if ml.ml_bool(ml.isempty(a)):
        b = a
        return b
    n = ml.length(a)
    if ml.ml_bool(ml.ml_le(n, 1)):
        b = a
        return b
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 0)):
        ml.error('CHEBFUN:trigratinterp:chopCoeffs', 'coefficients must be odd in length')
    midIdx = ml.ml_mrdivide(ml.ml_add(n, 1), 2)
    a1 = ml.abs(ml.ml_get(a, ml.ml_colon(midIdx, ml.ml_end(a, 0, 1))))
    a2 = ml.abs(ml.ml_get(a, ml.ml_colon(midIdx, 1, ml.ml_neg(1))))
    aa = ml.ml_mrdivide(ml.ml_add(a1, a2), 2)
    idx = ml.find(ml.ml_gt(ml.abs(aa), tol), 1, 'last')
    b = ml.ml_get(a, ml.ml_colon(ml.ml_add(ml.ml_sub(midIdx, idx), 1), ml.ml_sub(ml.ml_add(midIdx, idx), 1)))
    return b

def sincosine_to_exponential(a: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    tmp = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(a, ml.ml_colon(3, ml.ml_end(a, 0, 1), 2)), ml.ml_mtimes(1j, ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1), 2)))), 2)
    c = ml.ml_vertcat(ml.flipud(ml.conj(tmp)), ml.ml_get(a, 1), tmp)
    return c

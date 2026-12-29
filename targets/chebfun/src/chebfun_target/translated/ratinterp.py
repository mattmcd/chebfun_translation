"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/ratinterp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ratinterp(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        residues = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, parseInputs, *(varargin[0] if varargin else ()))
        dom = _out_0
        f = _out_1
        m = _out_2
        n = _out_3
        NN = _out_4
        xi = _out_5
        xi_type = _out_6
        tol = _out_7
        N = ml.ml_sub(NN, 1)
        N1 = ml.ml_add(N, 1)
        ts = ml.ml_mtimes(tol, ml.norm(f, ml.inf))
        _out_0, _out_1 = ml.ml_call_nargout(2, checkSymmetries, f, xi, xi_type, N, N1, ts)
        fEven = _out_0
        fOdd = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, assembleMatrices, f, n, xi, xi_type, N1)
        Z = _out_0
        R = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, computeDenominatorCoeffs, Z, m, n, fEven, fOdd, N1, ts)
        b = _out_0
        n = _out_1
        a = computeNumeratorCoeffs(f, m, n, xi_type, Z, b, fEven, fOdd, N, N1)
        _out_0, _out_1 = ml.ml_call_nargout(2, trimCoeffs, a, b, tol, ts)
        a = _out_0
        b = _out_1
        mu = ml.ml_sub(ml.length(a), 1)
        nu = ml.ml_sub(ml.length(b), 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructRatApprox, xi_type, R, a, b, mu, nu, dom)
        p = _out_0
        q = _out_1
        r = _out_2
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

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        f = ml.ml_empty()
        m = ml.ml_empty()
        n = ml.ml_empty()
        NN = ml.ml_empty()
        xi = ml.ml_empty()
        xi_type = ml.ml_empty()
        tol = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            ml.error('CHEBFUN:ratinterp:tooFewArgs', 'Not enough input arguments.')
        elif ml.ml_bool(ml.ml_gt(_nargin, 7)):
            ml.error('CHEBFUN:ratinterp:tooManyArgs', 'Too many input arguments.')
        if ml.ml_bool(ml.ml_eq(_nargin, 7)):
            dom = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(dom))) and ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfloat(dom))) or ml.ml_bool(ml.ml_not(ml.isequal(ml.size(dom), ml.ml_horzcat(1, 2)))))))):
                ml.error('CHEBFUN:ratinterp:badDom1', 'Domain should be a 1 x 2 row vector of endpoints.')
            if ml.ml_bool(ml.ml_le(ml.diff(dom), 0)):
                ml.error('CHEBFUN:ratinterp:badDom2', 'Invalid domain.')
        elif ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))) or ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 1)), ml.ml_horzcat(1, 2))))))):
            dom = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        else:
            dom = ml.ml_empty()
        varargin = ml.ml_horzcat(varargin, ml.repmat(ml.ml_cell((ml.ml_empty(),)), ml.ml_horzcat(1, ml.ml_sub(6, ml.length(varargin)))))
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, ml.deal, *(varargin[0] if varargin else ()))
        f = _out_0
        m = _out_1
        n = _out_2
        NN = _out_3
        xi = _out_4
        tol = _out_5
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(m)))) or ml.ml_bool(ml.isempty(n)))):
            ml.error('CHEBFUN:ratinterp:mandatoryArgs', 'Interpolation data and polynomial degrees must be specified.')
        if ml.ml_bool(ml.isempty(dom)):
            if ml.ml_bool(ml.isa(f, 'chebfun')):
                dom = domain(f)
                dom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
            else:
                dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        if ml.ml_bool(ml.isa(dom, 'domain')):
            ml.warning('CHEBFUN:ratinterp:domainDeprecated', ml.ml_horzcat('Using a DOMAIN object as an input to RATINTERP is deprecated.\\n', 'Specify domains using a two-element row vector instead.'))
            ml.warning('off', 'CHEBFUN:ratinterp:domainDeprecated')
            dom = ml.double(dom)
        if ml.ml_bool(ml.isempty(NN)):
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(xi))) and ml.ml_bool(ml.isfloat(xi)))):
                NN = ml.length(xi)
            elif ml.ml_bool(ml.isfloat(f)):
                NN = ml.length(f)
            else:
                NN = ml.ml_add(ml.ml_add(m, n), 1)
        else:
            if ml.ml_bool(ml.ml_lt(NN, ml.ml_add(ml.ml_add(m, n), 1))):
                ml.error('CHEBFUN:ratinterp:nodeCount', 'Number of nodes NN should be at least M + N + 1.')
        if ml.ml_bool(ml.isempty(xi)):
            xi = chebpts(NN, 2)
            xi_type = 'TYPE2'
        elif ml.ml_bool(ml.isfloat(xi)):
            if ml.ml_bool(ml.ml_ne(ml.length(xi), NN)):
                ml.error('CHEBFUN:ratinterp:lengthXI', 'Input vector XI does not have the correct length.')
            xi = ml.ml_mrdivide(ml.ml_mtimes(2.0, ml.ml_sub(xi, ml.ml_mtimes(0.5, ml.sum(dom)))), ml.diff(dom))
            xi_type = 'ARBITRARY'
        elif ml.ml_bool(ml.ischar(xi)):
            xi_type = xi
            if ml.ml_bool((ml.ml_bool(ml.strcmpi(xi, 'TYPE0')) or ml.ml_bool(ml.strcmpi(xi, 'UNITROOTS')))):
                xi_type = 'TYPE0'
                xi = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(NN, 1), 1))), NN))
            elif ml.ml_bool(ml.strcmpi(xi, 'TYPE1')):
                xi = chebpts(NN, 1)
            elif ml.ml_bool(ml.strcmpi(xi, 'TYPE2')):
                xi = chebpts(NN, 2)
            elif ml.ml_bool(ml.strncmpi(xi, 'EQUI', 4)):
                xi = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, NN))
            else:
                ml.error('CHEBFUN:ratinterp:badXIType', 'Unrecognized type of nodes XI.')
        else:
            ml.error('CHEBFUN:ratinterp:badXI', 'XI must be a vector of nodes or a string.')
        if ml.ml_bool(ml.ml_not(ml.isfloat(f))):
            f = ml.ml_get(f, ml.ml_add(ml.ml_mtimes(0.5, ml.sum(dom)), ml.ml_mtimes(ml.ml_mtimes(0.5, ml.diff(dom)), xi)))
        elif ml.ml_bool(ml.ml_ne(ml.length(f), NN)):
            ml.error('CHEBFUN:ratinterp:lengthF', 'Input vector F does not have the correct length.')
        if ml.ml_bool(ml.isempty(tol)):
            tol = 1e-14
        return ml.ml_return_n(_nargout, dom, f, m, n, NN, xi, xi_type, tol)

def checkSymmetries(f: Any = _UNSET, xi: Any = _UNSET, xi_type: Any = _UNSET, N: Any = _UNSET, N1: Any = _UNSET, ts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        fEven = ml.ml_empty()
        fOdd = ml.ml_empty()
        fEven = ml.false
        fOdd = ml.false
        if ml.ml_bool(ml.strncmpi(xi_type, 'TYPE', 4)):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '0')):
                if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                    M = ml.floor(ml.ml_mrdivide(N, 2))
                    fl = ml.ml_get(f, ml.ml_colon(2, ml.ml_add(M, 1)))
                    fr = ml.ml_get(f, ml.ml_colon(ml.ml_sub(ml.ml_add(N, 2), M), ml.ml_end(f, 0, 1)))
                    fEven = ml.ml_lt(ml.norm(ml.ml_sub(fl, fr), ml.inf), ts)
                    fOdd = ml.ml_lt(ml.norm(ml.ml_add(fl, fr), ml.inf), ts)
            else:
                M = ml.ceil(ml.ml_mrdivide(N, 2))
                fl = ml.ml_get(f, ml.ml_colon(1, M))
                fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(ml.ml_sub(N1, M), 1), ml.ml_neg(1)))
                fEven = ml.ml_lt(ml.norm(ml.ml_sub(fl, fr), ml.inf), ts)
                fOdd = ml.ml_lt(ml.norm(ml.ml_add(fl, fr), ml.inf), ts)
        else:
            M = ml.floor(ml.ml_mrdivide(N, 2))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, xi)
            xs = _out_0
            ind = _out_1
            xl = ml.ml_get(xs, ml.ml_colon(1, ml.ml_add(M, 1)))
            xr = ml.ml_get(xs, ml.ml_colon(ml.ml_end(xs, 0, 1), ml.ml_sub(N1, M), ml.ml_neg(1)))
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(xl, xr), ml.inf), ts)):
                xi = xs
                f = ml.ml_get(f, ind)
                M = ml.ceil(ml.ml_mrdivide(N, 2))
                fl = ml.ml_get(f, ml.ml_colon(1, M))
                fr = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 1), ml.ml_add(ml.ml_sub(N1, M), 1), ml.ml_neg(1)))
                fEven = ml.ml_lt(ml.norm(ml.ml_sub(fl, fr), ml.inf), ts)
                fOdd = ml.ml_lt(ml.norm(ml.ml_add(fl, fr), ml.inf), ts)
        return ml.ml_return_n(_nargout, fEven, fOdd)

def assembleMatrices(f: Any = _UNSET, n: Any = _UNSET, xi: Any = _UNSET, xi_type: Any = _UNSET, N1: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Z = ml.ml_empty()
        R = ml.ml_empty()
        C = ml.ml_empty()
        col = ml.ml_empty()
        if ml.ml_bool(ml.strncmpi(xi_type, 'type', 4)):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '0')):
                row = ml.ml_mrdivide(ml.conj(ml.fft(ml.conj(f))), N1)
                col = ml.ml_mrdivide(ml.fft(f), N1)
                col = ml.ml_set_cow(col, ml.ml_get(row, 1), 1)
                Z = ml.toeplitz(col, ml.ml_get(row, ml.ml_colon(1, ml.ml_add(n, 1))))
            elif ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '1')):
                D = chebtech1.coeffs2vals(ml.eye(N1))
                Z = chebtech1.vals2coeffs(ml.ml_mtimes(ml.diag(f), ml.ml_get(D, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(n, 1)))))
            else:
                D = chebtech2.coeffs2vals(ml.eye(N1))
                Z = chebtech2.vals2coeffs(ml.ml_mtimes(ml.diag(f), ml.ml_get(D, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(n, 1)))))
            R = ml.ml_empty()
        else:
            C = ml.ones(N1)
            C = ml.ml_set_cow(C, xi, ml.ML_COLON, 2)
            for k in ml.ml_iter(ml.ml_colon(3, N1)):
                C = ml.ml_set_cow(C, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, xi), ml.ml_get(C, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_get(C, ml.ML_COLON, ml.ml_sub(k, 2))), ml.ML_COLON, k)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, C)
            C = _out_0
            R = _out_1
            Z = ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(C), ml.diag(f)), ml.ml_get(C, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(n, 1))))
        return ml.ml_return_n(_nargout, Z, R)

def computeDenominatorCoeffs(Z: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, fEven: Any = _UNSET, fOdd: Any = _UNSET, N1: Any = _UNSET, ts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        b = ml.ml_empty()
        shift = ml.xor(fEven, ml.ml_eq(ml.mod(m, 2), 1))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(n, 0)) and ml.ml_bool((ml.ml_bool(ml.ml_not((ml.ml_bool(fOdd) or ml.ml_bool(fEven)))) or ml.ml_bool(ml.ml_gt(n, 1)))))):
            while ml.ml_bool(ml.true):
                if ml.ml_bool(ml.ml_not((ml.ml_bool(fOdd) or ml.ml_bool(fEven)))):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_get(Z, ml.ml_colon(ml.ml_add(m, 2), N1), ml.ml_colon(1, ml.ml_add(n, 1))), 0)
                    U = _out_0
                    S = _out_1
                    V = _out_2
                    ns = n
                    b = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
                else:
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_get(Z, ml.ml_colon(ml.ml_add(ml.ml_add(m, 2), shift), N1, 2), ml.ml_colon(1, ml.ml_add(n, 1), 2)), 0)
                    U = _out_0
                    S = _out_1
                    V = _out_2
                    ns = ml.floor(ml.ml_mrdivide(n, 2))
                    b = ml.zeros(ml.ml_add(n, 1), 1)
                    b = ml.ml_set_cow(b, ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2)), ml.ml_colon(1, ml.ml_end(b, 0, 1), 2))
                ssv = ml.ml_get(S, ns, ns)
                if ml.ml_bool(ml.ml_gt(ssv, ts)):
                    break
                else:
                    s = ml.diag(ml.ml_get(S, ml.ml_colon(1, ns), ml.ml_colon(1, ns)))
                    if ml.ml_bool((ml.ml_bool(fEven) or ml.ml_bool(fOdd))):
                        n = ml.ml_sub(n, ml.ml_mtimes(2, ml.sum(ml.ml_le(ml.ml_sub(s, ssv), ts))))
                    else:
                        n = ml.ml_sub(n, ml.sum(ml.ml_le(ml.ml_sub(s, ssv), ts)))
                    if ml.ml_bool(ml.ml_eq(n, 0)):
                        b = 1
                        break
                    elif ml.ml_bool(ml.ml_eq(n, 1)):
                        if ml.ml_bool(fEven):
                            b = ml.ml_vertcat(1, 0)
                            break
                        elif ml.ml_bool(fOdd):
                            b = ml.ml_vertcat(0, 1)
                            break
        elif ml.ml_bool(ml.ml_gt(n, 0)):
            if ml.ml_bool(fEven):
                b = ml.ml_vertcat(1, 0)
            elif ml.ml_bool(fOdd):
                b = ml.ml_vertcat(0, 1)
        else:
            b = 1
        return ml.ml_return_n(_nargout, b, n)

def computeNumeratorCoeffs(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, xi_type: Any = _UNSET, Z: Any = _UNSET, b: Any = _UNSET, fEven: Any = _UNSET, fOdd: Any = _UNSET, N: Any = _UNSET, N1: Any = _UNSET) -> Any:
    a = ml.ml_empty()
    if ml.ml_bool(ml.strncmpi(xi_type, 'type', 4)):
        if ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '0')):
            a = ml.fft(ml.ml_times(ml.ifft(b, N1, 1), f))
            a = ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1)))
        elif ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '1')):
            b_pad = ml.ml_vertcat(b, ml.zeros(ml.ml_sub(N, n), 1))
            a = chebtech1.vals2coeffs(ml.ml_times(chebtech1.coeffs2vals(b_pad), f))
            a = ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1)))
        elif ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '2')):
            b_pad = ml.ml_vertcat(b, ml.zeros(ml.ml_sub(N, n), 1))
            a = chebtech2.vals2coeffs(ml.ml_times(chebtech2.coeffs2vals(b_pad), f))
            a = ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1)))
    else:
        a = ml.ml_mtimes(ml.ml_get(Z, ml.ml_colon(1, ml.ml_add(m, 1)), ml.ml_colon(1, ml.ml_add(n, 1))), b)
    if ml.ml_bool(fEven):
        a = ml.ml_set_cow(a, 0, ml.ml_colon(2, ml.ml_end(a, 0, 1), 2))
    elif ml.ml_bool(fOdd):
        a = ml.ml_set_cow(a, 0, ml.ml_colon(1, ml.ml_end(a, 0, 1), 2))
    return a

def trimCoeffs(a: Any = _UNSET, b: Any = _UNSET, tol: Any = _UNSET, ts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        at = ml.ml_empty()
        bt = ml.ml_empty()
        at = a
        bt = b
        if ml.ml_bool(ml.ml_gt(tol, 0)):
            nna = ml.ml_gt(ml.abs(at), ts)
            nnb = ml.ml_gt(ml.abs(bt), tol)
            at = ml.ml_get(at, ml.ml_colon(1, ml.find(nna, 1, 'last')))
            bt = ml.ml_get(bt, ml.ml_colon(1, ml.find(nnb, 1, 'last')))
            while ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(at))) and ml.ml_bool(ml.ml_not(ml.isempty(bt))))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(at, 1)), ts)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(bt, 1)), ts)))):
                at = ml.ml_get(at, ml.ml_colon(2, ml.ml_end(at, 0, 1)))
                bt = ml.ml_get(bt, ml.ml_colon(2, ml.ml_end(bt, 0, 1)))
        if ml.ml_bool(ml.isempty(at)):
            at = 0
            bt = 1
        return ml.ml_return_n(_nargout, at, bt)

def constructRatApprox(xi_type: Any = _UNSET, R: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, mu: Any = _UNSET, nu: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        if ml.ml_bool(ml.strncmpi(xi_type, 'type', 4)):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '0')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructRatApproxROU, a, b, mu, nu, dom)
                p = _out_0
                q = _out_1
                r = _out_2
            elif ml.ml_bool(ml.ml_eq(ml.ml_get(xi_type, 5), '1')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructRatApproxCheb1, a, b, mu, nu, dom)
                p = _out_0
                q = _out_1
                r = _out_2
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructRatApproxCheb2, a, b, mu, nu, dom)
                p = _out_0
                q = _out_1
                r = _out_2
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, constructRatApproxArb, R, a, b, mu, nu, dom)
            p = _out_0
            q = _out_1
            r = _out_2
        return ml.ml_return_n(_nargout, p, q, r)

def constructRatApproxROU(a: Any = _UNSET, b: Any = _UNSET, mu: Any = _UNSET, nu: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        md = ml.ml_mtimes(0.5, ml.sum(dom))
        ihd = ml.ml_mrdivide(2.0, ml.diff(dom))
        px = ml.ml_mtimes(ml.ml_get(a, ml.ml_end(a, 0, 1)), ml.ones(ml.ml_add(mu, 1), 1))
        x = chebpts(ml.ml_add(mu, 1))
        for k in ml.ml_iter(ml.ml_colon(mu, 1, ml.ml_neg(1))):
            px = ml.ml_add(ml.ml_get(a, k), ml.ml_times(x, px))
        p = chebfun(px, dom, 'tech', chebtech2)
        if ml.ml_bool(ml.ml_gt(nu, 0)):
            qx = ml.ml_mtimes(ml.ml_get(b, ml.ml_end(b, 0, 1)), ml.ones(ml.ml_add(nu, 1), 1))
            x = chebpts(ml.ml_add(nu, 1))
            for k in ml.ml_iter(ml.ml_colon(nu, 1, ml.ml_neg(1))):
                qx = ml.ml_add(ml.ml_get(b, k), ml.ml_times(x, qx))
            q = chebfun(qx, dom, 'tech', chebtech2)
            r = (lambda a=a, b=b, ihd=ihd, md=md, mu=mu, nu=nu: (lambda x: ml.ml_rdivide(ml.polyval(ml.ml_get(a, ml.ml_colon(ml.ml_add(mu, 1), 1, ml.ml_neg(1))), ml.ml_mtimes(ihd, ml.ml_sub(x, md))), ml.polyval(ml.ml_get(b, ml.ml_colon(ml.ml_add(nu, 1), 1, ml.ml_neg(1))), ml.ml_mtimes(ihd, ml.ml_sub(x, md))))))()
        else:
            q = chebfun(b, dom, 'tech', chebtech2)
            r = (lambda a=a, b=b, ihd=ihd, md=md, mu=mu: (lambda x: ml.ml_mrdivide(ml.polyval(ml.ml_get(a, ml.ml_colon(ml.ml_add(mu, 1), 1, ml.ml_neg(1))), ml.ml_mtimes(ihd, ml.ml_sub(x, md))), b)))()
        return ml.ml_return_n(_nargout, p, q, r)

def constructRatApproxCheb1(a: Any = _UNSET, b: Any = _UNSET, mu: Any = _UNSET, nu: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        wp = ml.ml_empty()
        wq = ml.ml_empty()
        md = ml.ml_mtimes(0.5, ml.sum(dom))
        ihd = ml.ml_mrdivide(2.0, ml.diff(dom))
        tech = chebtech1
        px = chebtech1.coeffs2vals(a)
        p = chebfun(px, dom, 'tech', tech)
        if ml.ml_bool(ml.ml_gt(nu, 0)):
            qx = chebtech1.coeffs2vals(b)
            wp = ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, ml.ml_colon(0, mu)), 1), ml.pi), ml.ml_mtimes(2, ml.ml_add(mu, 1))))
            wp = ml.ml_set_cow(wp, ml.ml_neg(ml.ml_get(wp, ml.ml_colon(2, ml.ml_end(wp, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(wp, 0, 1), 2))
            wp = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(wp, ml.ml_mpower(2, ml.ml_sub(mu, nu))), ml.ml_add(mu, 1)), ml.ml_add(nu, 1))
            wq = ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, ml.ml_colon(0, nu)), 1), ml.pi), ml.ml_mtimes(2, ml.ml_add(nu, 1))))
            wq = ml.ml_set_cow(wq, ml.ml_neg(ml.ml_get(wq, ml.ml_colon(2, ml.ml_end(wq, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(wq, 0, 1), 2))
            q = chebfun(qx, dom, 'tech', tech)
            r = (lambda ihd=ihd, md=md, mu=mu, nu=nu, px=px, qx=qx, wp=wp, wq=wq: (lambda x: ratbary(ml.ml_mtimes(ihd, ml.ml_sub(x, md)), px, qx, chebpts(ml.ml_add(mu, 1), 1), chebpts(ml.ml_add(nu, 1), 1), wp, wq)))()
        else:
            q = chebfun(b, dom, 'tech', tech)
            r = (lambda b=b, p=p: (lambda x: ml.ml_mrdivide(ml.ml_get(p, x), b)))()
        return ml.ml_return_n(_nargout, p, q, r)

def constructRatApproxCheb2(a: Any = _UNSET, b: Any = _UNSET, mu: Any = _UNSET, nu: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        wp = ml.ml_empty()
        wq = ml.ml_empty()
        md = ml.ml_mtimes(0.5, ml.sum(dom))
        ihd = ml.ml_mrdivide(2.0, ml.diff(dom))
        p = chebfun(a, dom, 'coeffs')
        if ml.ml_bool(ml.ml_gt(nu, 0)):
            q = chebfun(b, dom, 'coeffs')
            px = chebtech2.coeffs2vals(a)
            qx = chebtech2.coeffs2vals(b)
            wp = ml.ones(1, ml.ml_add(mu, 1))
            wp = ml.ml_set_cow(wp, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(wp, 0, 1), 2))
            wp = ml.ml_set_cow(wp, 0.5, 1)
            wp = ml.ml_set_cow(wp, ml.ml_mtimes(0.5, ml.ml_get(wp, ml.ml_end(wp, 0, 1))), ml.ml_end(wp, 0, 1))
            wp = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(wp, ml.ml_mpower(ml.ml_neg(2), ml.ml_sub(mu, nu))), mu), nu)
            wq = ml.ones(1, ml.ml_add(nu, 1))
            wq = ml.ml_set_cow(wq, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(wq, 0, 1), 2))
            wq = ml.ml_set_cow(wq, 0.5, 1)
            wq = ml.ml_set_cow(wq, ml.ml_mtimes(0.5, ml.ml_get(wq, ml.ml_end(wq, 0, 1))), ml.ml_end(wq, 0, 1))
            r = (lambda ihd=ihd, md=md, mu=mu, nu=nu, px=px, qx=qx, wp=wp, wq=wq: (lambda x: ratbary(ml.ml_mtimes(ihd, ml.ml_sub(x, md)), px, qx, chebpts(ml.ml_add(mu, 1), 2), chebpts(ml.ml_add(nu, 1), 2), wp, wq)))()
        else:
            q = chebfun(b, dom, 'tech', chebtech2)
            r = (lambda b=b, p=p: (lambda x: ml.ml_mrdivide(ml.ml_get(p, x), b)))()
        return ml.ml_return_n(_nargout, p, q, r)

def constructRatApproxArb(R: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, mu: Any = _UNSET, nu: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        Cf = ml.ml_empty()
        Cf = ml.ones(ml.ml_add(mu, 1))
        Cf = ml.ml_set_cow(Cf, chebpts(ml.ml_add(mu, 1)), ml.ML_COLON, 2)
        for k in ml.ml_iter(ml.ml_colon(3, ml.ml_add(mu, 1))):
            Cf = ml.ml_set_cow(Cf, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, ml.ml_get(Cf, ml.ML_COLON, 2)), ml.ml_get(Cf, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_get(Cf, ml.ML_COLON, ml.ml_sub(k, 2))), ml.ML_COLON, k)
        Cf = ml.ml_mrdivide(Cf, ml.ml_get(R, ml.ml_colon(1, ml.ml_add(mu, 1)), ml.ml_colon(1, ml.ml_add(mu, 1))))
        p = chebfun(ml.ml_mtimes(ml.ml_get(Cf, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(mu, 1))), a), dom, 'tech', chebtech2)
        if ml.ml_bool(ml.ml_gt(nu, 0)):
            Cf = ml.ones(ml.ml_add(nu, 1))
            Cf = ml.ml_set_cow(Cf, chebpts(ml.ml_add(nu, 1)), ml.ML_COLON, 2)
            for k in ml.ml_iter(ml.ml_colon(3, ml.ml_add(nu, 1))):
                Cf = ml.ml_set_cow(Cf, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, ml.ml_get(Cf, ml.ML_COLON, 2)), ml.ml_get(Cf, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_get(Cf, ml.ML_COLON, ml.ml_sub(k, 2))), ml.ML_COLON, k)
            Cf = ml.ml_mrdivide(Cf, ml.ml_get(R, ml.ml_colon(1, ml.ml_add(nu, 1)), ml.ml_colon(1, ml.ml_add(nu, 1))))
            q = chebfun(ml.ml_mtimes(ml.ml_get(Cf, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(nu, 1))), b), dom, 'tech', chebtech2)
            r = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.ml_get(p, x), ml.ml_get(q, x))))()
        else:
            q = chebfun(ml.ml_mrdivide(b, ml.ml_get(R, 1, 1)), dom, 'tech', chebtech2)
            r = (lambda R=R, b=b, p=p: (lambda x: ml.ml_mrdivide(ml.ml_get(p, x), ml.ml_mrdivide(b, ml.ml_get(R, 1, 1)))))()
        return ml.ml_return_n(_nargout, p, q, r)

def ratbary(x: Any = _UNSET, px: Any = _UNSET, qx: Any = _UNSET, xp: Any = _UNSET, xq: Any = _UNSET, wp: Any = _UNSET, wq: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    lp = ml.ml_empty()
    lq = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(x, 1), 1)) and ml.ml_bool(ml.ml_gt(ml.size(x, 2), 1)))):
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(x, 2))):
            y = ml.ml_set_cow(y, ratbary(ml.ml_get(x, ml.ML_COLON, k), px, qx, xp, xq, wp, wq), ml.ML_COLON, k)
        return y
    np = ml.length(px)
    nq = ml.length(qx)
    pxw = ml.ml_times(ml.ml_transpose(px), wp)
    qxw = ml.ml_times(ml.ml_transpose(qx), wq)
    for i in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
        dxpinv = ml.ml_rdivide(1.0, ml.ml_sub(ml.ml_get(x, i), ml.ml_get(xp, ml.ML_COLON)))
        ind = ml.find(ml.ml_not(ml.isfinite(dxpinv)))
        if ml.ml_bool(ml.ml_not(ml.isempty(ind))):
            y = ml.ml_set_cow(y, ml.ml_get(px, ind), i)
        else:
            y = ml.ml_set_cow(y, ml.ml_mtimes(pxw, dxpinv), i)
        dxqinv = ml.ml_rdivide(1.0, ml.ml_sub(ml.ml_get(x, i), ml.ml_get(xq, ml.ML_COLON)))
        ind = ml.find(ml.ml_not(ml.isfinite(dxqinv)))
        if ml.ml_bool(ml.ml_not(ml.isempty(ind))):
            y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_get(y, i), ml.ml_get(qx, ind)), i)
        else:
            y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_get(y, i), ml.ml_mtimes(qxw, dxqinv)), i)
    llp = ml.ml_sub(ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, np), ml.repmat(ml.ml_ctranspose(xp), ml.length(x), 1))
    lp = ml.prod(llp, 2)
    if ml.ml_bool(ml.ml_not(ml.isfinite(lp))):
        lp = ml.exp(ml.sum(ml.log(llp), 2))
    lp = ml.ml_set_cow(lp, 1, ml.ml_eq(lp, 0))
    llq = ml.ml_sub(ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, nq), ml.repmat(ml.ml_ctranspose(xq), ml.length(x), 1))
    lq = ml.prod(llq, 2)
    if ml.ml_bool(ml.ml_not(ml.isfinite(lq))):
        lq = ml.exp(ml.sum(ml.log(llq), 2))
    lq = ml.ml_set_cow(lq, 1, ml.ml_eq(lq, 0))
    y = ml.reshape(ml.ml_rdivide(ml.ml_times(ml.ml_get(y, ml.ML_COLON), lp), lq), ml.size(x))
    return y

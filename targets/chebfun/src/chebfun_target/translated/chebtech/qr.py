"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
abstractQR = LazySymbol('chebfun_target.translated.abstractQR', 'abstractQR')
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def qr(f: Any = _UNSET, outputFlag: Any = _UNSET, methodFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, outputFlag, methodFlag) if _a is not _UNSET])
        Q = ml.ml_empty()
        R = ml.ml_empty()
        E = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            Q = f
            R = ml.ml_empty()
            E = ml.ml_empty()
            return ml.ml_return_n(_nargout, Q, R, E)
        defaultMethod = 'built-in'
        defaultOutput = 'matrix'
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(methodFlag)))):
            methodFlag = defaultMethod
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(outputFlag)))):
            outputFlag = defaultOutput
        if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 1)):
            R = ml.sqrt(ml.ml_dispatch('innerProduct', f, f))
            Q = ml.ml_rdivide(f, R)
            E = 1
            return ml.ml_return_n(_nargout, Q, R, E)
        if ml.ml_bool(ml.strcmpi(methodFlag, 'householder')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, qr_householder, f, outputFlag)
            Q = _out_0
            R = _out_1
            E = _out_2
        else:
            if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, qr_builtin, f, outputFlag)
                Q = _out_0
                R = _out_1
                E = _out_2
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, qr_builtin, f, outputFlag)
                Q = _out_0
                R = _out_1
        return ml.ml_return_n(_nargout, Q, R, E)

def qr_builtin(f: Any = _UNSET, outputFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        R = ml.ml_empty()
        E = ml.ml_empty()
        s = ml.ml_empty()
        WP = _PERSIST.get('qr_builtin:WP', ml.ml_empty())
        invWP = _PERSIST.get('qr_builtin:invWP', ml.ml_empty())
        type = _PERSIST.get('qr_builtin:type', ml.ml_empty())
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
        n = _out_0
        m = _out_1
        if ml.ml_bool(ml.ml_lt(n, m)):
            f = ml.ml_dispatch('prolong', f, m)
            n = m
        if ml.ml_bool(ml.ml_le(n, 4000)):
            if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.length(WP), n)) or ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(type))) and ml.ml_bool(ml.ml_not(ml.isa(f, type))))))):
                xc = f.chebpts(n)
                vc = f.barywts(n)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
                xl = _out_0
                wl = _out_1
                vl = _out_2
                P = barymat(xl, xc, vc)
                W = ml.spdiags(ml.sqrt(ml.ml_transpose(wl)), 0, n, n)
                Winv = ml.spdiags(ml.ml_rdivide(1, ml.sqrt(ml.ml_transpose(wl))), 0, n, n)
                Pinv = barymat(xc, xl, vl)
                WP = ml.ml_mtimes(W, P)
                _PERSIST['qr_builtin:WP'] = WP
                invWP = ml.ml_mtimes(Pinv, Winv)
                _PERSIST['qr_builtin:invWP'] = invWP
                type = ml.class_(f)
                _PERSIST['qr_builtin:type'] = type
            values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
            if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, ml.ml_mtimes(WP, values), 0)
                Q = _out_0
                R = _out_1
                E = _out_2
                if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.strcmpi(outputFlag, 'vector')) or ml.ml_bool(ml.isequal(outputFlag, 0))))):
                    I = ml.eye(m)
                    E = ml.ml_get(I, ml.ML_COLON, E)
            else:
                converted = ml.ml_mtimes(WP, values)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, converted, 0)
                Q = _out_0
                R = _out_1
            s = ml.sign(ml.diag(R))
            s = ml.ml_set_cow(s, 1, ml.ml_not(s))
            S = ml.spdiags(s, 0, m, m)
            Q = ml.ml_mtimes(ml.ml_mtimes(invWP, Q), S)
            Q_coeffs = f.vals2coeffs(Q)
            R = ml.ml_mtimes(S, R)
        else:
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, legpts, n)
            x = _out_0
            wl = _out_1
            ignored = _out_2
            th = _out_3
            W = ml.spdiags(ml.sqrt(ml.ml_transpose(wl)), 0, n, n)
            Winv = ml.spdiags(ml.ml_rdivide(1, ml.sqrt(ml.ml_transpose(wl))), 0, n, n)
            if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                converted = ml.ml_mtimes(W, chebfun.ndct(ml.ml_getfield(f, 'coeffs')))
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, converted, 0)
                Q = _out_0
                R = _out_1
                E = _out_2
                if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.strcmpi(outputFlag, 'vector')) or ml.ml_bool(ml.isequal(outputFlag, 0))))):
                    I = ml.eye(m)
                    E = ml.ml_get(I, ml.ML_COLON, E)
            else:
                converted = ml.ml_mtimes(W, chebfun.ndct(x, ml.ml_getfield(f, 'coeffs'), th))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, converted, 0)
                Q = _out_0
                R = _out_1
            s = ml.sign(ml.diag(R))
            s = ml.ml_set_cow(s, 1, ml.ml_not(s))
            S = ml.spdiags(s, 0, m, m)
            Q = ml.ml_mtimes(ml.ml_mtimes(Winv, Q), S)
            Q_coeffs = leg2cheb(chebfun.idlt(Q))
            R = ml.ml_mtimes(S, R)
        f = ml.ml_setfield(f, 'coeffs', Q_coeffs)
        return ml.ml_return_n(_nargout, f, R, E)

def qr_householder(f: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, flag) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        R = ml.ml_empty()
        Eperm = ml.ml_empty()
        E = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
        n = _out_0
        numCols = _out_1
        tol = ml.ml_mtimes(ml.eps, ml.max(ml.ml_dispatch('vscale', f)))
        newN = ml.ml_mtimes(2, ml.max(n, numCols))
        A = ml.get(ml.ml_dispatch('prolong', f, newN), 'values')
        x = f.chebpts(newN)
        w = f.quadwts(newN)
        ip = (lambda w=w: (lambda f, g: ml.ml_mtimes(w, ml.ml_times(ml.conj(f), g))))()
        E = ml.ones(ml.size(A))
        E = ml.ml_set_cow(E, x, ml.ML_COLON, 2)
        for k in ml.ml_iter(ml.ml_colon(3, numCols)):
            E = ml.ml_set_cow(E, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_sub(ml.ml_mtimes(2, k), 3), x), ml.ml_get(E, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_mtimes(ml.ml_sub(k, 2), ml.ml_get(E, ml.ML_COLON, ml.ml_sub(k, 2)))), ml.ml_sub(k, 1)), ml.ML_COLON, k)
        for k in ml.ml_iter(ml.ml_colon(1, numCols)):
            E = ml.ml_set_cow(E, ml.ml_mtimes(ml.ml_get(E, ml.ML_COLON, k), ml.sqrt(ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(2, k), 1), 2))), ml.ML_COLON, k)
        _out_0, _out_1 = ml.ml_call_nargout(2, abstractQR, A, E, ip, (lambda v: ml.norm(v, ml.inf)), tol)
        Q = _out_0
        R = _out_1
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(Q))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_empty(), ml.ml_colon(ml.ml_add(ml.ml_mrdivide(newN, 2), 1), ml.ml_end(ml.ml_getfield_or_empty(f, 'coeffs'), 0, 2)), ml.ML_COLON)
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
        if ml.ml_bool(ml.ml_eq(_nargout, 3)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.strcmp(flag, 'vector')))):
                Eperm = ml.ml_colon(1, numCols)
            else:
                Eperm = ml.eye(numCols)
        return ml.ml_return_n(_nargout, f, R, Eperm)

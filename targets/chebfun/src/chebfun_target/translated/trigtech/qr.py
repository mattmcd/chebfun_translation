"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
abstractQR = LazySymbol('chebfun_target.translated.abstractQR', 'abstractQR')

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

def qr_householder(f: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, flag) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        R = ml.ml_empty()
        Eperm = ml.ml_empty()
        E = ml.ml_empty()
        E1 = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
        n = _out_0
        numCols = _out_1
        tol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f)))
        newN = ml.ml_mtimes(2, ml.max(n, numCols))
        A = ml.get(ml.ml_dispatch('prolong', f, newN), 'values')
        x = f.trigpts(newN)
        w = f.quadwts(newN)
        ip = (lambda w=w: (lambda f, g: ml.ml_mtimes(w, ml.ml_times(ml.conj(f), g))))()
        E1 = ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.pi, x), ml.ml_colon(0, ml.floor(ml.ml_mrdivide(numCols, 2)))))
        E1 = ml.ml_set_cow(E1, ml.ml_mrdivide(ml.ml_get(E1, ml.ML_COLON, 1), ml.sqrt(2)), ml.ML_COLON, 1)
        E2 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, x), ml.ml_colon(1, ml.ml_sub(ml.ceil(ml.ml_mrdivide(numCols, 2)), 1))))
        E = ml.zeros(ml.size(A))
        E = ml.ml_set_cow(E, E1, ml.ML_COLON, ml.ml_horzcat(1, ml.ml_colon(2, ml.ml_end(E, 1, 2), 2)))
        E = ml.ml_set_cow(E, E2, ml.ML_COLON, ml.ml_colon(3, ml.ml_end(E, 1, 2), 2))
        _out_0, _out_1 = ml.ml_call_nargout(2, abstractQR, A, E, ip, (lambda v: ml.norm(v, ml.inf)), tol)
        Q = _out_0
        R = _out_1
        f = ml.ml_setfield(f, 'values', Q)
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(Q))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'isReal'), ml.all(ml.ml_getfield(f, 'isReal')), ml.ML_COLON)
        f = ml.ml_setfield(f, 'isReal', _nested_tmp)
        f = ml.ml_dispatch('prolong', f, n)
        if ml.ml_bool(ml.ml_eq(_nargout, 3)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.strcmp(flag, 'vector')))):
                Eperm = ml.ml_colon(1, numCols)
            else:
                Eperm = ml.eye(numCols)
        return ml.ml_return_n(_nargout, f, R, Eperm)

def qr_builtin(f: Any = _UNSET, outputFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        R = ml.ml_empty()
        E = ml.ml_empty()
        s = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
        nf = _out_0
        mf = _out_1
        n = ml.max(nf, mf)
        isReal = ml.all(ml.ml_getfield(f, 'isReal'))
        f = ml.ml_dispatch('prolong', f, n)
        if ml.ml_bool(isReal):
            f = ml.ml_setfield(f, 'values', ml.real(ml.ml_getfield(f, 'values')))
        if ml.ml_bool(ml.ml_eq(_nargout, 3)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, ml.ml_getfield(f, 'values'), 0)
            Q = _out_0
            R = _out_1
            E = _out_2
            if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.strcmpi(outputFlag, 'vector')) or ml.ml_bool(ml.isequal(outputFlag, 0))))):
                I = ml.eye(mf)
                E = ml.ml_get(I, ml.ML_COLON, E)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(f, 'values'), 0)
            Q = _out_0
            R = _out_1
        s = ml.sign(ml.diag(R))
        s = ml.ml_set_cow(s, 1, ml.ml_not(s))
        S = ml.spdiags(s, 0, mf, mf)
        Q = ml.ml_mtimes(Q, S)
        R = ml.ml_mtimes(S, R)
        w = ml.ml_mrdivide(2, n)
        W = ml.sqrt(w)
        Q = ml.ml_mrdivide(Q, W)
        R = ml.ml_mtimes(W, R)
        f = ml.ml_setfield(f, 'values', Q)
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(Q))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'isReal'), isReal, ml.ML_COLON)
        f = ml.ml_setfield(f, 'isReal', _nested_tmp)
        f = ml.ml_dispatch('prolong', f, nf)
        return ml.ml_return_n(_nargout, f, R, E)

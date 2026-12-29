"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/inufft.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def inufft(f: Any = _UNSET, x: Any = _UNSET, type: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, x, type, tol) if _a is not _UNSET])
        c = ml.ml_empty()
        p = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            p = (lambda fvals: ml.ifft(fvals))
            c = ml.ml_get(p, f)
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            _out_0, _out_1 = ml.ml_call_nargout(2, inufft2, f, x, ml.eps)
            c = _out_0
            p = _out_1
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.ml_eq(ml.numel(type), 1)):
                if ml.ml_bool(ml.ml_eq(type, 1)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, inufft1, f, x, ml.eps)
                    c = _out_0
                    p = _out_1
                elif ml.ml_bool(ml.ml_eq(type, 2)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, inufft2, f, x, ml.eps)
                    c = _out_0
                    p = _out_1
                else:
                    ml.error('CHEBFUN:CHEBFUN:inufft:type', 'Unrecognised NUFFT type.')
            elif ml.ml_bool(ml.ml_eq(ml.numel(type), ml.size(f, 1))):
                ml.error('CHEBFUN:CHEBFUN:inufft:three', 'Type 3 NUIFFT has not been implemented')
            else:
                ml.error('CHEBFUN:CHEBFUN:inufft:syntax', 'Unrecognised input arguments to INUFFT.')
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(type), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(tol), 1)))):
                if ml.ml_bool(ml.ml_eq(type, 1)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, inufft1, f, x, tol)
                    c = _out_0
                    p = _out_1
                elif ml.ml_bool(ml.ml_eq(type, 2)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, inufft2, f, x, tol)
                    c = _out_0
                    p = _out_1
                else:
                    ml.error('CHEBFUN:CHEBFUN:inufft:type', 'Unrecognised INUFFT type.')
            elif ml.ml_bool(ml.ml_eq(ml.numel(type), ml.size(f, 1))):
                ml.error('CHEBFUN:CHEBFUN:inufft:three', 'Type 3 NUIFFT has not been implemented')
            elif ml.ml_bool(ml.ml_gt(ml.numel(tol), 1)):
                ml.error('CHEBFUN:CHEBFUN:inufft:tol', 'Tolerance parameter to INUFFT must be a scalar.')
            else:
                ml.error('CHEBFUN:CHEBFUN:inufft:syntax', 'Unrecognised input arguments to INUFFT.')
        else:
            ml.error('CHEBFUN:CHEBFUN:inufft:syntax', 'Unrecognised input arguments to INUFFT.')
        return ml.ml_return_n(_nargout, c, p)

def inufft1(f: Any = _UNSET, omega: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        c = ml.ml_empty()
        p = ml.ml_empty()
        row = ml.ml_empty()
        def plan1(f: Any = _UNSET) -> Any:
            c = ml.ml_empty()
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.pcg, Afun, f, ml.ml_mtimes(100, tol), 50)
            c = _out_0
            flag = _out_1
            relres = _out_2
            c = ml.ml_get(pt, c)
            if ml.ml_bool(ml.ml_ne(flag, 0)):
                ml.warning('CHEBFUN:CHEBFUN:inufft1:tolerance', ml.ml_horzcat('Conjugate gradient method failed to converge to a ', 'tolerance of %1.2e in %d iterations.  ', 'Tolerance reached was %1.2e.'), ml.ml_mtimes(100, tol), 50, relres)
            return c

        N = ml.size(omega, 1)
        col = chebfun.nufft(ml.ones(N, 1), omega, 1)
        row = ml.conj(col)
        row = ml.ml_set_cow(row, ml.ml_get(col, 1), 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.nufft, f, ml.ml_mrdivide(omega, N), 2)
        pt = _out_1
        pt = (lambda pt=pt: (lambda f: ml.conj(ml.ml_get(pt, ml.conj(f)))))()
        Afun = (lambda col=col, row=row: (lambda f: fastToeplitz(col, row, f)))()
        c = plan1(f)
        p = plan1
        return ml.ml_return_n(_nargout, c, p)

def inufft2(f: Any = _UNSET, x: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        c = ml.ml_empty()
        p = ml.ml_empty()
        row = ml.ml_empty()
        def plan2(f: Any = _UNSET) -> Any:
            c = ml.ml_empty()
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.pcg, AFun, ml.ml_get(pct, f), ml.ml_mtimes(100, tol), 50)
            c = _out_0
            flag = _out_1
            relres = _out_2
            if ml.ml_bool(ml.ml_ne(flag, 0)):
                ml.warning('CHEBFUN:CHEBFUN:inufft2:tolerance', ml.ml_horzcat('Conjugate gradient method failed to converge to a ', 'tolerance of %1.2e in %d iterations.  ', 'Tolerance reached was %1.2e.'), ml.ml_mtimes(100, tol), 50, relres)
            return c

        N = ml.size(x, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.nufft, ml.ones(N, 1), ml.ml_mtimes(N, x), 1)
        row = _out_0
        pct = _out_1
        col = ml.conj(row)
        row = ml.ml_set_cow(row, ml.ml_get(col, 1), 1)
        pct = (lambda pct=pct: (lambda f: ml.conj(ml.ml_get(pct, ml.conj(f)))))()
        AFun = (lambda col=col, row=row: (lambda c: fastToeplitz(col, row, c)))()
        c = plan2(f)
        p = plan2
        return ml.ml_return_n(_nargout, c, p)

def fastToeplitz(col: Any = _UNSET, row: Any = _UNSET, x: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    m = ml.size(x, 1)
    b = fastCirculant(ml.ml_vertcat(col, 0, ml.ml_get(row, ml.ml_colon(ml.ml_end(row, 0, 1), 2, ml.ml_neg(1)))), ml.ml_vertcat(x, ml.zeros(m, 1)))
    b = ml.ml_get(b, ml.ml_colon(1, m))
    return b

def fastCirculant(col: Any = _UNSET, x: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    d = ml.fft(col)
    b = ml.ifft(ml.ml_times(d, ml.fft(x)))
    return b

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
abstractQR = LazySymbol('chebfun_target.translated.abstractQR', 'abstractQR')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def qr(A: Any = _UNSET, econ: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, econ) if _a is not _UNSET])
        Q = ml.ml_empty()
        R = ml.ml_empty()
        Rhat = ml.ml_empty()
        s = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_ne(econ, 0)))):
            ml.error('CHEBFUN:CHEBFUN:qr:twoargs', ml.ml_horzcat('Use qr(A) or qr(A, 0) for QR decomposition of an array-valued ', 'CHEBFUN or quasimatrix'))
        elif ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
            ml.error('CHEBFUN:CHEBFUN:qr:transpose', 'CHEBFUN QR works only for column CHEBFUN objects.')
        elif ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(ml.ml_get(A, 1), 'domain'))))):
            ml.error('CHEBFUN:CHEBFUN:qr:infdomain', 'CHEBFUN QR does not support unbounded domains.')
        numCols = ml.ml_dispatch('numColumns', A)
        if ml.ml_bool(ml.ml_eq(numCols, 1)):
            R = ml.sqrt(ml.ml_dispatch('innerProduct', A, A))
            if ml.ml_bool(ml.ml_ne(R, 0)):
                Q = ml.ml_rdivide(A, R)
            else:
                Q = ml.ml_add(ml.ml_rdivide(1, ml.sqrt(ml.diff(ml.ml_getfield(A, 'domain')))), ml.ml_mtimes(0, A))
            return ml.ml_return_n(_nargout, Q, R)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'quasi2cheb', A)
        A = _out_0
        isArrayValued = _out_1
        if ml.ml_bool((ml.ml_bool(isArrayValued) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(A, 'funs')), 1)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_cell_get(ml.ml_getfield(A, 'funs', False), 1))
            Q = _out_0
            R = _out_1
            Q = chebfun(ml.ml_cell((Q,)))
        elif ml.ml_bool(isArrayValued):
            numFuns = ml.numel(ml.ml_getfield(A, 'funs'))
            Q = ml.cell(numFuns, 1)
            Rhat = Q
            for k in ml.ml_iter(ml.ml_colon(1, numFuns)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_cell_get(ml.ml_getfield(A, 'funs', False), k))
                Q = ml.ml_cell_set(Q, _out_0, k)
                Rhat = ml.ml_cell_set(Rhat, _out_1, k)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.cell2mat(Rhat))
            Qhat = _out_0
            R = _out_1
            R = ml.ml_get(R, ml.ml_colon(1, numCols), ml.ML_COLON)
            Qhat = ml.ml_get(Qhat, ml.ML_COLON, ml.ml_colon(1, numCols))
            s = ml.sign(ml.diag(R))
            s = ml.ml_set_cow(s, 1, ml.ml_not(s))
            S = ml.spdiags(s, 0, numCols, numCols)
            Qhat = ml.ml_mtimes(Qhat, S)
            R = ml.ml_mtimes(S, R)
            m = ml.cellfun((lambda v: ml.size(v, 1)), Rhat)
            Qhat = ml.mat2cell(Qhat, m, numCols)
            Q = ml.cellfun(ml.ml_mtimes, Q, Qhat, 'UniformOutput', ml.false)
            Q = chebfun(Q)
        else:
            L = legpoly(ml.ml_colon(0, ml.ml_sub(numCols, 1)), domain(A), 'norm', 1)
            L = ml.ml_dispatch('cheb2quasi', L)
            _out_0, _out_1 = ml.ml_call_nargout(2, abstractQR, A, L, (lambda *_a: ml.ml_dispatch('innerProduct', *_a)), (lambda *_a: ml.ml_dispatch('normest', *_a)))
            Q = _out_0
            R = _out_1
        return ml.ml_return_n(_nargout, Q, R)

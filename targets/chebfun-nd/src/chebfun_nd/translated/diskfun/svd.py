"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/svd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
legvals2chebvals = LazySymbol('chebfun_target.translated.legvals2chebvals', 'legvals2chebvals')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def svd(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        C = ml.ml_dispatch('restrict', C, ml.ml_horzcat(0, 1))
        _out_0, _out_1 = ml.ml_call_nargout(2, diskQR, C)
        QwC = _out_0
        RwC = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, R)
        QwR = _out_0
        RwR = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(ml.ml_mtimes(RwC, D), ml.ml_transpose(RwR)))
        U = _out_0
        S = _out_1
        V = _out_2
        U = ml.ml_mtimes(QwC, U)
        V = ml.ml_mtimes(QwR, V)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            varargout = ml.ml_cell((U, S, V))
        else:
            varargout = ml.ml_cell((ml.diag(S),))
        return ml.ml_unpack_varargout(varargout, _nargout)

def diskQR(A: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Q = ml.ml_empty()
        R = ml.ml_empty()
        s = ml.ml_empty()
        n = ml.ml_add(ml.length(A), 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n, ml.ml_horzcat(0, 1))
        r = _out_0
        w = _out_1
        WR = ml.spdiags(ml.sqrt(ml.ml_times(ml.ml_transpose(w), r)), 0, n, n)
        invWR = ml.spdiags(ml.ml_rdivide(1, ml.sqrt(ml.ml_times(ml.ml_transpose(w), r))), 0, n, n)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(WR, ml.ml_get(A, r, ml.ML_COLON)), 0)
        discreteQ = _out_0
        discreteR = _out_1
        s = ml.sign(ml.diag(discreteR))
        s = ml.ml_set_cow(s, 1, ml.ml_not(s))
        S = ml.diag(s)
        discreteQ = ml.ml_mtimes(ml.ml_mtimes(invWR, discreteQ), S)
        discreteR = ml.ml_mtimes(S, discreteR)
        Q = chebfun(legvals2chebvals(discreteQ), ml.ml_horzcat(0, 1))
        R = discreteR
        return ml.ml_return_n(_nargout, Q, R)

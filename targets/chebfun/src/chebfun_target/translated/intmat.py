"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/intmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def intmat(N: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    K = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, N, *(varargin[0] if varargin else ()))
    m = _out_0
    n = _out_1
    p = _out_2
    dom = _out_3
    K = chebfun(ml.eye(n), dom)
    K = ml.cumsum(K, p)
    K = ml.feval(K, chebpts(m, dom))
    return K

def parseInputs(N: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        m = ml.ml_empty()
        n = ml.ml_empty()
        p = ml.ml_empty()
        dom = ml.ml_empty()
        p = 1
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        if ml.ml_bool(ml.isscalar(N)):
            n = N
            m = n
        else:
            m = ml.ml_get(N, 1)
            n = ml.ml_get(N, 2)
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            v = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.isnumeric(v)):
                if ml.ml_bool(ml.isscalar(v)):
                    p = v
                else:
                    dom = v
            else:
                ml.error('CHEBFUN:intmat:unknown', 'Unknown input of type %s.', ml.class_(v))
        return ml.ml_return_n(_nargout, m, n, p, dom)

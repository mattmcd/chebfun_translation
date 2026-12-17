"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/mergeDeltas.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mergeDeltas(A: Any = _UNSET, u: Any = _UNSET, B: Any = _UNSET, v: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        D = ml.ml_empty()
        w = ml.ml_empty()
        szA = ml.size(A)
        szB = ml.size(B)
        if ml.ml_bool((ml.ml_bool(ml.any(ml.ml_eq(szA, 0))) and ml.ml_bool(ml.any(ml.ml_eq(szB, 0))))):
            D = ml.ml_empty()
            w = ml.ml_empty()
            return ml.ml_return_n(_nargout, D, w)
        elif ml.ml_bool(ml.any(ml.ml_eq(szA, 0))):
            D = B
            w = v
            return ml.ml_return_n(_nargout, D, w)
        elif ml.ml_bool(ml.any(ml.ml_eq(szB, 0))):
            D = A
            w = u
            return ml.ml_return_n(_nargout, D, w)
        d = ml.ml_sub(ml.ml_get(szA, 1), ml.ml_get(szB, 1))
        if ml.ml_bool(ml.ml_ge(d, 0)):
            B = ml.ml_vertcat(B, ml.zeros(d, ml.ml_get(szB, 2)))
        else:
            A = ml.ml_vertcat(A, ml.zeros(ml.ml_neg(d), ml.ml_get(szA, 2)))
        D = ml.ml_horzcat(A, B)
        w = ml.ml_horzcat(u, v)
        _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeColumns, D, w)
        D = _out_0
        w = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.cleanColumns, D, w)
        D = _out_0
        w = _out_1
        D = deltafun.cleanRows(D)
        return ml.ml_return_n(_nargout, D, w)

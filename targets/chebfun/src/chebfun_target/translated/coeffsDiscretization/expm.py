"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/expm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def expm(disc: Any = _UNSET, t: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        E = ml.ml_empty()
        P = ml.ml_empty()
        PA = ml.ml_empty()
        S = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(t, 0)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'matrix', disc)
            ignored = _out_0
            P = _out_1
            ignored = _out_2
            E = ml.eye(ml.size(P, 2))
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'matrix', disc)
            PA = _out_0
            P = _out_1
            B = _out_2
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, P)
            mRed = _out_0
            mOrig = _out_1
            dims = ml.ml_getfield(disc, 'dimension')
            S = ml.zeros(mRed)
            olddim = 0
            for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(dims))):
                newdim = ml.ml_add(olddim, ml.ml_get(dims, jj))
                convert = ultraS.convertmat(ml.ml_get(dims, jj), 0, ml.ml_getfield(disc, 'outputSpace'))
                S = ml.ml_set_cow(S, convert, ml.ml_colon(ml.ml_add(olddim, 1), newdim), ml.ml_colon(ml.ml_add(olddim, 1), newdim))
                olddim = newdim
            Q = ml.ml_mldivide(ml.ml_vertcat(B, P), ml.ml_vertcat(ml.zeros(ml.ml_sub(mOrig, mRed), mRed), ml.eye(mRed)))
            PA = ml.ml_set_cow(PA, ml.ml_empty(), ml.ml_colon(1, ml.size(B, 1)), ml.ML_COLON)
            E = ml.expm(ml.ml_mtimes(ml.ml_mtimes(t, ml.ml_mldivide(S, PA)), Q))
            E = ml.ml_mtimes(ml.ml_mtimes(Q, E), P)
        return ml.ml_return_n(_nargout, E, P)

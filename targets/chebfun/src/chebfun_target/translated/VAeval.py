"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/VAeval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def VAeval(Z: Any = _UNSET, Hes: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (Z, Hes) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if Hes is not _UNSET:
            Hes = ml.ml_copy(Hes)
        R0 = ml.ml_empty()
        R1 = ml.ml_empty()
        D = ml.ml_empty()
        Pol = ml.ml_empty()
        Q = ml.ml_empty()
        M = ml.length(Z)
        Pol = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            Pol = ml.ml_cell_get(varargin, 1)
        H = ml.ml_cell_get(Hes, 1)
        Hes = ml.ml_set_cow(Hes, ml.ml_empty(), 1)
        n = ml.size(H, 2)
        Q = ml.ones(M, 1)
        D = ml.zeros(M, 1)
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            hkk = ml.ml_get(H, ml.ml_add(k, 1), k)
            Q = ml.ml_set_cow(Q, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(Z, ml.ml_get(Q, ml.ML_COLON, k)), ml.ml_mtimes(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(1, k)), ml.ml_get(H, ml.ml_colon(1, k), k))), hkk), ml.ML_COLON, ml.ml_add(k, 1))
            D = ml.ml_set_cow(D, ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_times(Z, ml.ml_get(D, ml.ML_COLON, k)), ml.ml_mtimes(ml.ml_get(D, ml.ML_COLON, ml.ml_colon(1, k)), ml.ml_get(H, ml.ml_colon(1, k), k))), ml.ml_get(Q, ml.ML_COLON, k)), hkk), ml.ML_COLON, ml.ml_add(k, 1))
        R0 = Q
        R1 = D
        while ml.ml_bool(ml.ml_not(ml.isempty(Pol))):
            pol = ml.ml_cell_get(Pol, 1)
            Pol = ml.ml_set_cow(Pol, ml.ml_empty(), 1)
            H = ml.ml_cell_get(Hes, 1)
            Hes = ml.ml_set_cow(Hes, ml.ml_empty(), 1)
            np = ml.length(pol)
            Q = ml.ones(M, 1)
            D = ml.zeros(M, 1)
            for k in ml.ml_iter(ml.ml_colon(1, np)):
                Zpki = ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_get(pol, k)))
                hkk = ml.ml_get(H, ml.ml_add(k, 1), k)
                Q = ml.ml_set_cow(Q, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_get(Q, ml.ML_COLON, k), Zpki), ml.ml_mtimes(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(1, k)), ml.ml_get(H, ml.ml_colon(1, k), k))), hkk), ml.ML_COLON, ml.ml_add(k, 1))
                D = ml.ml_set_cow(D, ml.ml_mrdivide(ml.ml_sub(ml.ml_sub(ml.ml_times(ml.ml_get(D, ml.ML_COLON, k), Zpki), ml.ml_mtimes(ml.ml_get(D, ml.ML_COLON, ml.ml_colon(1, k)), ml.ml_get(H, ml.ml_colon(1, k), k))), ml.ml_times(ml.ml_get(Q, ml.ML_COLON, k), ml.ml_power(Zpki, 2))), hkk), ml.ML_COLON, ml.ml_add(k, 1))
            R0 = ml.ml_horzcat(R0, ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(Q, 1, 2))))
            R1 = ml.ml_horzcat(R1, ml.ml_get(D, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(D, 1, 2))))
        return ml.ml_return_n(_nargout, R0, R1)

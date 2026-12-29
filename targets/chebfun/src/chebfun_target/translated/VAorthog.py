"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/VAorthog.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def VAorthog(Z: Any = _UNSET, n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (Z, n) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        Hes = ml.ml_empty()
        R = ml.ml_empty()
        H = ml.ml_empty()
        Pol = ml.ml_empty()
        Q = ml.ml_empty()
        M = ml.length(Z)
        Pol = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            Pol = ml.ml_cell_get(varargin, 1)
        Q = ml.ones(M, 1)
        H = ml.zeros(ml.ml_add(n, 1), n)
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            q = ml.ml_times(Z, ml.ml_get(Q, ml.ML_COLON, k))
            for j in ml.ml_iter(ml.ml_colon(1, k)):
                H = ml.ml_set_cow(H, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(Q, ml.ML_COLON, j)), q), M), j, k)
                q = ml.ml_sub(q, ml.ml_mtimes(ml.ml_get(H, j, k), ml.ml_get(Q, ml.ML_COLON, j)))
            H = ml.ml_set_cow(H, ml.ml_mrdivide(ml.norm(q), ml.sqrt(M)), ml.ml_add(k, 1), k)
            Q = ml.ml_set_cow(Q, ml.ml_mrdivide(q, ml.ml_get(H, ml.ml_add(k, 1), k)), ml.ML_COLON, ml.ml_add(k, 1))
        Hes = ml.ml_cell_set(Hes, H, 1)
        R = Q
        while ml.ml_bool(ml.ml_not(ml.isempty(Pol))):
            pol = ml.ml_cell_get(Pol, 1)
            Pol = ml.ml_set_cow(Pol, ml.ml_empty(), 1)
            np = ml.length(pol)
            H = ml.zeros(np, ml.ml_sub(np, 1))
            Q = ml.ones(M, 1)
            for k in ml.ml_iter(ml.ml_colon(1, np)):
                q = ml.ml_rdivide(ml.ml_get(Q, ml.ML_COLON, k), ml.ml_sub(Z, ml.ml_get(pol, k)))
                for j in ml.ml_iter(ml.ml_colon(1, k)):
                    H = ml.ml_set_cow(H, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(Q, ml.ML_COLON, j)), q), M), j, k)
                    q = ml.ml_sub(q, ml.ml_mtimes(ml.ml_get(H, j, k), ml.ml_get(Q, ml.ML_COLON, j)))
                H = ml.ml_set_cow(H, ml.ml_mrdivide(ml.norm(q), ml.sqrt(M)), ml.ml_add(k, 1), k)
                Q = ml.ml_set_cow(Q, ml.ml_mrdivide(q, ml.ml_get(H, ml.ml_add(k, 1), k)), ml.ML_COLON, ml.ml_add(k, 1))
            Hes = ml.ml_cell_set(Hes, H, ml.ml_add(ml.length(Hes), 1))
            R = ml.ml_horzcat(R, ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(Q, 1, 2))))
        return ml.ml_return_n(_nargout, Hes, R)

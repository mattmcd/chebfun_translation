"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/fadi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fadi(A: Any = _UNSET, B: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET, p: Any = _UNSET, q: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        UX = ml.ml_empty()
        DX = ml.ml_empty()
        VX = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, M)
        m = _out_0
        rho = _out_1
        n = ml.size(N, 1)
        RankOfSolution = ml.ml_mtimes(rho, ml.numel(p))
        UX = ml.zeros(m, RankOfSolution)
        VX = ml.zeros(n, RankOfSolution)
        DX = ml.diag(ml.kron(ml.ml_sub(q, p), ml.ones(1, rho)))
        Im = ml.speye(m)
        In = ml.speye(n)
        UX = ml.ml_set_cow(UX, ml.ml_mldivide(ml.ml_add(A, ml.ml_mtimes(ml.ml_get(p, 1), Im)), M), ml.ML_COLON, ml.ml_colon(1, rho))
        VX = ml.ml_set_cow(VX, ml.ml_mldivide(ml.ml_add(B, ml.ml_mtimes(ml.ml_get(q, 1), In)), N), ml.ML_COLON, ml.ml_colon(1, rho))
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.numel(p), 1))):
            UX = ml.ml_set_cow(UX, ml.ml_mtimes(ml.ml_add(A, ml.ml_mtimes(ml.ml_get(q, j), Im)), ml.ml_mldivide(ml.ml_add(A, ml.ml_mtimes(ml.ml_get(p, ml.ml_add(j, 1)), Im)), ml.ml_get(UX, ml.ML_COLON, ml.ml_add(ml.ml_mtimes(ml.ml_sub(j, 1), rho), ml.ml_colon(1, rho))))), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(j, rho), ml.ml_colon(1, rho)))
            VX = ml.ml_set_cow(VX, ml.ml_mtimes(ml.ml_add(B, ml.ml_mtimes(ml.ml_get(p, j), In)), ml.ml_mldivide(ml.ml_add(B, ml.ml_mtimes(ml.ml_get(q, ml.ml_add(j, 1)), In)), ml.ml_get(VX, ml.ML_COLON, ml.ml_add(ml.ml_mtimes(ml.ml_sub(j, 1), rho), ml.ml_colon(1, rho))))), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(j, rho), ml.ml_colon(1, rho)))
        return ml.ml_return_n(_nargout, UX, DX, VX)

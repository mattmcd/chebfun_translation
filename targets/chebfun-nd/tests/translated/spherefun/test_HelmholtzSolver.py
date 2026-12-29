"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_HelmholtzSolver.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_HelmholtzSolver() -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pass_ = ml.ml_empty()
        tol = 1e-10
        for k in ml.ml_iter(ml.ml_horzcat(1, 2, 3, 4)):
            if ml.ml_bool(ml.ml_eq(k, 1)):
                m = 60
                n = 40
            elif ml.ml_bool(ml.ml_eq(k, 2)):
                m = 61
                n = 41
            elif ml.ml_bool(ml.ml_eq(k, 3)):
                m = 62
                n = 42
            else:
                m = 63
                n = 43
            nxt = 1
            for L in ml.ml_iter(ml.ml_colon(0, 3)):
                for M in ml.ml_iter(ml.ml_colon(0, L)):
                    f = spherefun.sphharm(L, M)
                    K = 100.1
                    u = spherefun.helmholtz(ml.ml_mtimes(ml.ml_sub(ml.ml_mpower(K, 2), ml.ml_mtimes(L, ml.ml_add(L, 1))), f), K, m, n)
                    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, f), 2), ml.ml_mtimes(100, tol)), nxt, k)
                    nxt = ml.ml_add(nxt, 1)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

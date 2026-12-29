"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_biharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_biharm() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    k = 1
    for ell in ml.ml_iter(ml.ml_horzcat(1, 2, 4, 5)):
        for m in ml.ml_iter(ml.ml_colon(0, ell)):
            f = spherefun.sphharm(ell, m)
            lap2 = ml.ml_dispatch('biharm', f)
            pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(lap2, 'pivotValues')), ml.numel(ml.ml_getfield(f, 'pivotValues'))), k, 1)
            err = ml.ml_set_cow(err, ml.ml_mrdivide(SampleError(ml.ml_mtimes(ml.ml_mpower(ml.ml_mtimes(ell, ml.ml_add(ell, 1)), 2), f), lap2), ml.ml_mpower(ml.ml_mtimes(ell, ml.ml_add(ell, 1)), 2)), k)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(ml.ml_mtimes(ml.ml_mpower(ml.ml_mtimes(ell, ml.ml_add(ell, 1)), 2), f), lap2), ml.ml_mtimes(ml.ml_mpower(ml.ml_mtimes(ell, ml.ml_add(ell, 1)), 2), tol)), k, 2)
            k = ml.ml_add(k, 1)
    pass_ = ml.ml_ctranspose(ml.ml_get(pass_, ml.ML_COLON))
    return pass_

def SampleError(h: Any = _UNSET, g: Any = _UNSET) -> Any:
    sample_error = ml.ml_empty()
    m = 6
    n = m
    _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n)
    x = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    L2 = _out_0
    T2 = _out_1
    F = ml.feval(h, L2, T2)
    approx = ml.ml_dispatch('fevalm', g, x, y)
    sample_error = ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(approx, ml.ML_COLON)), ml.inf)
    return sample_error

def getPoints(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        y = ml.ml_transpose(ml.linspace(0, ml.pi, m))
        return ml.ml_return_n(_nargout, x, y)

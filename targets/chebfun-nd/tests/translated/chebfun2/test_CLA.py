"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_CLA.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_CLA(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    D = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(200, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    seedRNG(0)
    gam = 10
    f = ml.ml_anon((lambda x, y: 0), '@(x,y)0')
    for n in ml.ml_iter(ml.ml_colon(1, 20)):
        x0 = ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1)
        y0 = ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1)
        df = (lambda gam=gam, x0=x0, y0=y0: ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(gam), ml.ml_add(ml.ml_power(ml.ml_sub(x, x0), 2), ml.ml_power(ml.ml_sub(y, y0), 2))))), '@(x,y)exp(-gam*((x-x0).^2+(y-y0).^2))'))()
        f = (lambda df=df, f=f: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(f, x, y), ml.ml_get(df, x, y))), '@(x,y)f(x,y)+df(x,y)'))()
    F = chebfun2(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(F, 'cols'))
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(Q, R), ml.ml_getfield(F, 'cols'))), tol), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(F, 'rows'))
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(Q, R), ml.ml_getfield(F, 'rows'))), tol), 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', F)
    C = _out_0
    D = _out_1
    R = _out_2
    for k in ml.ml_iter(ml.ml_colon(1, ml.size(D, 2))):
        if ml.ml_bool(ml.ml_lt(ml.ml_get(D, k, k), 0)):
            D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, k, k)), k, k)
            C = ml.ml_set_cow(C, ml.ml_neg(ml.ml_get(C, ml.ML_COLON, k)), ml.ML_COLON, k)
    G1 = ml.ml_mtimes(ml.ml_mtimes(C, D), ml.ml_transpose(R))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(G1, F)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G1)), tol), 4)
    G2 = ml.ml_mtimes(C, ml.ml_mtimes(D, ml.ml_transpose(R)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(G2, F)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G2)), tol), 6)
    G3 = ml.ml_mtimes(ml.ml_mtimes(C, ml.sqrt(D)), ml.ml_mtimes(ml.sqrt(D), ml.ml_transpose(R)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(G3, F)), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G3)), tol), 8)
    return pass_

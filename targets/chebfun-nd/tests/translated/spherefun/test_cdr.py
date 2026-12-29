"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_cdr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cdr() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda lambda_, theta: ml.ml_times(ml.sin(theta), ml.sin(lambda_))), '@(lambda,theta)sin(theta).*sin(lambda)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    D = _out_1
    R = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(C, R)), tol), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.4), 2), ml.ml_power(ml.ml_sub(y, 0.9), 2)), ml.ml_power(ml.ml_sub(z, 0.1), 2))))), '@(x,y,z)exp(-((x-.4).^2+(y-.9).^2+(z-.1).^2))'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    D = _out_1
    R = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebfun2((lambda f=f: ml.ml_anon((lambda lam, th: ml.feval(f, lam, th)), '@(lam,th)feval(f,lam,th)'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi)), ml.ml_mtimes(ml.ml_mtimes(C, D), ml.ml_ctranspose(R)))), tol), 2)
    return pass_

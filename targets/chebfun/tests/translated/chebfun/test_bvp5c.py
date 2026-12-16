"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_bvp5c.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bvp5c(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    d = ml.ml_horzcat(0, 4)
    y0 = chebfun(ml.ml_horzcat(1, 0), d, pref)
    solinit = bvpinit(ml.ml_horzcat(0, 1, 2, 3, 4), ml.ml_horzcat(1, 0))
    y = ml.ml_dispatch('bvp5c', twoode, twobc, y0)
    sol = ml.ml_dispatch('bvp5c', twoode, twobc, solinit)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_ctranspose(ml.ml_getfield(sol, 'y')), ml.feval(y, ml.ml_ctranspose(ml.ml_getfield(sol, 'x'))))))), 2e-2), 1)
    tol = 1e-4
    p_true = 17.096591689705100
    sol1_true = ml.ml_horzcat(ml.ml_neg(0.703689352093852), 1.033088348257337)
    q = 5
    lambda_ = 15
    mat4ode = (lambda q=q: (lambda x, y, lambda_: ml.ml_vertcat(ml.ml_get(y, 2), ml.ml_mtimes(ml.ml_neg(ml.ml_sub(lambda_, ml.ml_mtimes(ml.ml_mtimes(2, q), ml.cos(ml.ml_mtimes(2, x))))), ml.ml_get(y, 1)))))()
    mat4bc = (lambda ya, yb, lambda_: ml.ml_vertcat(ml.ml_get(ya, 2), ml.ml_get(yb, 2), ml.ml_sub(ml.ml_get(ya, 1), 1)))
    mat4init = (lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(4, x)), ml.ml_mtimes(ml.ml_neg(4), ml.sin(ml.ml_mtimes(4, x)))))
    opts = ml.odeset('AbsTol', 1e-5, 'RelTol', 1e-5)
    solinit = bvpinit(ml.linspace(0, ml.pi, 10), mat4init, lambda_)
    solinit = chebfun(mat4init, ml.ml_horzcat(0, ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'bvp5c', mat4ode, mat4bc, solinit, lambda_, opts)
    sol = _out_0
    p = _out_1
    sol1 = ml.feval(sol, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(sol1, sol1_true), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(p, p_true)), tol), 3)
    return pass_

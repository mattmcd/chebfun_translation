"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_syntax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    for jj in ml.ml_iter(ml.ml_colon(1, 2)):
        f = (lambda jj=jj: ml.ml_anon((lambda x, y, z: ml.ml_mtimes(jj, ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)jj*sin(x.*y.*z)'))()
        g = (lambda jj=jj: ml.ml_anon((lambda lam, th: ml.exp(ml.ml_power(ml.ml_times(ml.cos(lam), ml.sin(th)), jj))), '@(lam,th)exp((cos(lam).*sin(th)).^jj)'))()
        h = (lambda f=f, jj=jj: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_mtimes(jj, x)), ml.ml_get(f, x, y, z))), '@(x,y,z)cos(jj*x)+f(x,y,z)'))()
        fsphere = spherefun(f)
        gsphere = spherefun(g)
        hsphere = spherefun(h)
        F1 = spherefunv(f, g, h)
        F2 = spherefunv(ml.ml_cell((f,), (g,), (h,)))
        F3 = spherefunv(fsphere, gsphere, hsphere)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 1, jj)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F2, F3)), tol), 2, jj)
    pass_ = ml.ml_ctranspose(ml.ml_get(pass_, ml.ML_COLON))
    return pass_

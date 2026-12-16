"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_fracCalc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fracCalc(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    dom = ml.ml_horzcat(0, 1)
    xx = ml.ml_ctranspose(ml.linspace(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1), 10))
    x = chebfun('x', dom)
    q = ml.ml_mrdivide(ml.sqrt(2), 2)
    k = 1
    for n in ml.ml_iter(ml.ml_horzcat(1, 4)):
        U = ml.diff(ml.ml_power(x, n), q)
        tru = ml.ml_mtimes(ml.ml_rdivide(ml.gamma(ml.ml_add(n, 1)), ml.gamma(ml.ml_sub(ml.ml_add(n, 1), q))), chebfun((lambda n=n, q=q: (lambda x: ml.ml_power(x, ml.ml_sub(n, q))))(), dom, 'exps', ml.ml_horzcat(ml.ml_sub(n, q), 0)))
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(tru, xx), ml.ml_get(U, xx)), ml.inf), k)
        tol = ml.ml_set(tol, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', U)), ml.ml_dispatch('hscale', U)), k)
        k = ml.ml_add(k, 1)
    u = chebfun('exp(x)', dom)
    trueC = chebfun('erf(sqrt(x)).*exp(x) + 1./sqrt(pi*x)', dom, 'exps', ml.ml_horzcat(ml.ml_neg(0.5), 0))
    trueRL = chebfun('erf(sqrt(x)).*exp(x)', dom, 'exps', ml.ml_horzcat(0.5, 0))
    U = ml.diff(u, 0.5, 'Caputo')
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(trueRL, xx), ml.ml_get(U, xx)), ml.inf), 3)
    tol = ml.ml_set(tol, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', U)), ml.ml_dispatch('hscale', U)), 3)
    U = ml.diff(u, 0.5, 'RL')
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(trueC, xx), ml.ml_get(U, xx)), ml.inf), 4)
    tol = ml.ml_set(tol, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', U)), ml.ml_dispatch('hscale', U)), 4)
    xx = ml.ml_transpose(ml.linspace(ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.sqrt(2)), ml.pi), 0.1), ml.ml_sub(ml.pi, 0.1), 10))
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(ml.sqrt(2)), ml.pi), ml.pi))
    F = ml.cumsum(f)
    G = ml.ml_dispatch('fracInt', ml.ml_dispatch('fracInt', f, 0.3), 0.7)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(F, xx), ml.feval(G, xx)), ml.inf), 5)
    tol = ml.ml_set(tol, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', G)), ml.ml_dispatch('hscale', G)), 5)
    xx = ml.ml_ctranspose(ml.linspace(ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.sqrt(2)), ml.pi), 0.1), ml.ml_sub(ml.pi, 0.1), 10))
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(ml.sqrt(2)), ml.pi), ml.pi))
    F = ml.diff(f)
    G = ml.ml_dispatch('fracDiff', ml.ml_dispatch('fracDiff', f, 0.3), 0.7)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(F, xx), ml.feval(G, xx)), ml.inf), 6)
    tol = ml.ml_set(tol, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', G)), ml.ml_dispatch('hscale', G)), 6)
    x = chebfun('x', ml.ml_horzcat(0, 1))
    V = ml.ml_dispatch('cheb2quasi', ml.ml_dispatch('vander', x, 5))
    F = ml.diff(V, 0.5)
    err = ml.ml_set(err, 0, 7)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(V))):
        err = ml.ml_set(err, ml.ml_add(ml.ml_get(err, 7), ml.norm(ml.ml_sub(ml.diff(ml.ml_get(V, ml.ML_COLON, k), 0.5), ml.ml_get(F, ml.ML_COLON, k)))), 7)
    tol = ml.ml_set(tol, ml.ml_mtimes(10, ml.eps), 7)
    pass_ = ml.ml_lt(err, tol)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_intops.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_intops(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    L = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(0, 5)
    x = chebfun('x', d)
    N = chebop((lambda u: ml.ml_add(ml.ml_add(ml.diff(u), ml.ml_mtimes(2, u)), ml.ml_mtimes(5, ml.cumsum(u)))), d)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_get(u, 0)))
    u = ml.ml_mldivide(N, 1, pref)
    u_exact = ml.ml_times(ml.ml_mtimes(0.5, ml.exp(ml.ml_neg(x))), ml.sin(ml.ml_mtimes(2, x)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, u_exact)), 1)
    d = ml.ml_horzcat(0, 1)
    x = chebfun((lambda x: x), d)
    K = (lambda x, y: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_sub(x, y))))
    A = chebop((lambda K=K: (lambda x, u: ml.ml_add(u, ml.ml_dispatch('fred', K, u))))(), d)
    u = ml.ml_times(x, ml.exp(x))
    f = ml.ml_mtimes(A, u)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, ml.ml_mldivide(A, f, pref))), 2)
    d = ml.ml_horzcat(0, ml.pi)
    x = chebfun((lambda x: x), d)
    K = (lambda x, y: ml.ml_times(x, y))
    A = chebop((lambda K=K: (lambda x, u: ml.ml_sub(u, ml.ml_dispatch('volt', K, u))))(), d)
    f = ml.ml_add(ml.ml_times(ml.ml_power(x, 2), ml.cos(x)), ml.ml_times(ml.ml_sub(1, x), ml.sin(x)))
    u = ml.ml_mldivide(A, f, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, ml.sin(x))), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(A, u), f)), 4)
    pass_ = ml.ml_lt(err, tol)
    K = (lambda x, t: ml.exp(ml.ml_times(t, ml.ml_sub(x, t))))
    N = chebop((lambda K=K: (lambda x, y: ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.diff(y), y), ml.ml_times(ml.ml_times(x, ml.ml_add(1, ml.ml_mtimes(2, x))), ml.ml_dispatch('volt', K, y))), 1), ml.ml_mtimes(2, x))))())
    N = ml.ml_setfield(N, 'lbc', 1)
    y = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_add(ml.norm(ml.ml_get(ml.ml_getfield(N, 'op', False), y)), ml.abs(ml.ml_sub(ml.ml_get(y, 0), 1))), 5)
    K = (lambda x, y: ml.exp(ml.ml_neg(ml.ml_sub(x, y))))
    A = chebop((lambda K=K: (lambda x, u: ml.ml_add(ml.diff(u), ml.ml_dispatch('fred', K, u))))())
    A = ml.ml_setfield(A, 'lbc', 0)
    u = ml.ml_mldivide(A, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(A, u), 1), ml.inf), tol), 6)
    L = chebop((lambda u: ml.ml_add(ml.diff(u), ml.sum(u))), ml.ml_horzcat(0, 1))
    L = ml.ml_setfield(L, 'lbc', 1)
    u = ml.ml_mldivide(L, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, ml.ml_sub(1, ml.ml_mrdivide(ml.ml_mtimes(2, chebfun('x', ml.ml_horzcat(0, 1))), 3))), ml.inf), tol), 7)
    A = chebop((lambda x, u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), u)), ml.ml_times(ml.sum(u), u))))
    A = ml.ml_setfield(A, 'bc', 'periodic')
    u = ml.ml_mldivide(A, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(A, u), 1)), tol), 8)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x))))
    K = (lambda x, y: ml.cos(ml.ml_mtimes(ml.ml_neg(ml.pi), ml.ml_sub(x, y))))
    A = chebop((lambda K=K: (lambda x, u: ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(1, 25), ml.diff(u, 2)), ml.ml_dispatch('fred', K, u))))())
    A = ml.ml_setfield(A, 'bc', 'periodic')
    u = ml.ml_mldivide(A, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(A, u), f)), tol), 9)
    K = (lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x)))
    N = chebop((lambda K=K: (lambda x, u: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_neg(u), ml.exp(x)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, 3), x), ml.ml_sub(1, ml.exp(ml.ml_mtimes(3, x))))), ml.ml_mtimes(x, ml.ml_dispatch('volt', K, ml.ml_mpower(u, 3))))))(), ml.ml_horzcat(0, 1))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, chebfun(ml.exp, ml.ml_horzcat(0, 1)))), tol), 10)
    return pass_

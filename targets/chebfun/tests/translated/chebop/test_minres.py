"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_minres.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minres(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(pref, 'bvpTol'))
    a = (lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))
    c = (lambda x: ml.ml_mtimes(ml.ml_neg(0), x))
    L = (lambda a=a, c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(ml.ml_get(a, x), ml.diff(u)))), ml.ml_times(ml.ml_get(c, x), u))))()
    N = chebop(L)
    N = ml.ml_setfield(N, 'bc', 0)
    f = chebfun((lambda x: ml.ml_sub(1, ml.ml_mtimes(3, ml.ml_power(x, 2)))))
    u = ml.ml_mldivide(N, f)
    v = ml.minres(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 1)
    a = (lambda x: ml.ml_add(2, ml.cos(ml.ml_mtimes(ml.pi, x))))
    c = (lambda x: ml.ml_mtimes(ml.ml_neg(10), x))
    L = (lambda a=a, c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(ml.ml_get(a, x), ml.diff(u)))), ml.ml_times(ml.ml_get(c, x), u))))()
    N = chebop(L)
    N = ml.ml_setfield(N, 'bc', 0)
    f = chebfun((lambda x: ml.ml_sub(1, ml.ml_mtimes(3, ml.ml_power(x, 2)))))
    u = ml.ml_mldivide(N, f)
    v = ml.minres(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 2)
    a = (lambda x: ml.ml_add(2, ml.cos(ml.ml_mtimes(ml.pi, x))))
    c = (lambda x: ml.ml_sub(1, ml.ml_mtimes(10, ml.ml_power(x, 2))))
    L = (lambda a=a, c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(ml.ml_get(a, x), ml.diff(u)))), ml.ml_times(ml.ml_get(c, x), u))))()
    N = chebop(L)
    N = ml.ml_setfield(N, 'bc', 0)
    f = chebfun((lambda x: ml.ml_sub(1, ml.ml_mtimes(3, ml.ml_power(x, 2)))))
    u = ml.ml_mldivide(N, f)
    v = ml.minres(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 3)
    a = (lambda x: ml.ml_add(2, ml.cos(ml.ml_mtimes(ml.pi, x))))
    c = (lambda x: ml.ml_add(1, ml.ml_mtimes(10, ml.ml_power(x, 2))))
    L = (lambda a=a, c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(ml.ml_get(a, x), ml.diff(u)))), ml.ml_times(ml.ml_get(c, x), u))))()
    N = chebop(L)
    N = ml.ml_setfield(N, 'bc', 0)
    f = chebfun((lambda x: ml.ml_sub(1, ml.ml_mtimes(2, ml.ml_power(x, 2)))))
    u = ml.ml_mldivide(N, f)
    v = ml.minres(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 4)
    a = (lambda x: ml.ml_add(2, ml.cos(ml.ml_mtimes(ml.pi, x))))
    c = (lambda x: ml.ml_sub(1, ml.ml_mtimes(100, ml.ml_power(x, 2))))
    L = (lambda a=a, c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(ml.ml_get(a, x), ml.diff(u)))), ml.ml_times(ml.ml_get(c, x), u))))()
    N = chebop(L)
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', ml.ml_neg(1))
    f = chebfun((lambda x: ml.ml_sub(1, ml.ml_mtimes(2, ml.ml_power(x, 2)))))
    u = ml.ml_mldivide(N, f)
    v = ml.minres(N, f, ml.ml_empty(), 40)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 5)
    if ml.ml_bool(ml.ml_eq(ml.all(pass_), 1)):
        pass_ = 1
    return pass_

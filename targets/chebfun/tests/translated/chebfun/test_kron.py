"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_kron.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_kron(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(200, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun((lambda x: ml.ml_power(x, 2)), pref)
    g = chebfun((lambda y: ml.sin(y)), pref)
    h1 = chebfun2((lambda x, y: ml.ml_times(ml.ml_power(x, 2), ml.sin(y))))
    h2 = chebfun2((lambda x, y: ml.ml_times(ml.ml_power(y, 2), ml.sin(x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.kron(ml.ml_ctranspose(f), g))), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.kron(f, ml.ml_ctranspose(g)))), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_mtimes(g, ml.ml_ctranspose(f)))), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_mtimes(f, ml.ml_ctranspose(g)))), tol), 4)
    d = ml.ml_horzcat(ml.ml_neg(2), ml.pi, ml.ml_neg(ml.pi), 2)
    f = chebfun((lambda x: ml.ml_power(x, 2)), ml.ml_get(d, ml.ml_colon(1, 2)), pref)
    g = chebfun((lambda y: ml.sin(y)), ml.ml_get(d, ml.ml_colon(3, 4)), pref)
    h1 = chebfun2((lambda x, y: ml.ml_times(ml.ml_power(x, 2), ml.sin(y))), d)
    h2 = chebfun2((lambda x, y: ml.ml_times(ml.ml_power(y, 2), ml.sin(x))), ml.ml_horzcat(ml.ml_get(d, ml.ml_colon(3, 4)), ml.ml_get(d, ml.ml_colon(1, 2))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.kron(ml.ml_ctranspose(f), g))), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.kron(f, ml.ml_ctranspose(g)))), tol), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_mtimes(g, ml.ml_ctranspose(f)))), tol), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_mtimes(f, ml.ml_ctranspose(g)))), tol), 8)
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    F = ml.ml_horzcat(1, x, ml.ml_power(x, 2), ml.ml_power(x, 4))
    G = ml.ml_horzcat(1, ml.cos(x), ml.sin(x), ml.ml_power(x, 5))
    h1 = chebfun2((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_add(1, ml.ml_times(x, ml.cos(y))), ml.ml_times(ml.ml_power(x, 2), ml.sin(y))), ml.ml_times(ml.ml_power(x, 4), ml.ml_power(y, 5)))))
    h2 = chebfun2((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_add(1, ml.ml_times(y, ml.cos(x))), ml.ml_times(ml.ml_power(y, 2), ml.sin(x))), ml.ml_times(ml.ml_power(y, 4), ml.ml_power(x, 5)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.kron(ml.ml_ctranspose(F), G))), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.kron(F, ml.ml_ctranspose(G)))), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_mtimes(G, ml.ml_ctranspose(F)))), tol), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_mtimes(F, ml.ml_ctranspose(G)))), tol), 12)
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(2), 1), pref)
    y = chebfun('x', ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    d = ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(1), 1)
    F = ml.ml_horzcat(1, x, ml.ml_power(x, 2), ml.ml_power(x, 4))
    G = ml.ml_horzcat(1, ml.cos(y), ml.sin(y), ml.ml_power(y, 5))
    h1 = chebfun2((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_add(1, ml.ml_times(x, ml.cos(y))), ml.ml_times(ml.ml_power(x, 2), ml.sin(y))), ml.ml_times(ml.ml_power(x, 4), ml.ml_power(y, 5)))), d)
    h2 = chebfun2((lambda x, y: ml.ml_add(ml.ml_add(ml.ml_add(1, ml.ml_times(y, ml.cos(x))), ml.ml_times(ml.ml_power(y, 2), ml.sin(x))), ml.ml_times(ml.ml_power(y, 4), ml.ml_power(x, 5)))), ml.ml_horzcat(ml.ml_get(d, ml.ml_colon(3, 4)), ml.ml_get(d, ml.ml_colon(1, 2))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.kron(ml.ml_ctranspose(F), G))), tol), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.kron(F, ml.ml_ctranspose(G)))), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_mtimes(G, ml.ml_ctranspose(F)))), tol), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_mtimes(F, ml.ml_ctranspose(G)))), tol), 16)
    return pass_

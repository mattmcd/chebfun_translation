"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_promote_functional.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_promote_functional(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    pref = ml.ml_empty()
    tol = 1e-10
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.sum(u))))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), 1), ml.inf), tol), 1)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_times(u, ml.sum(u)))))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), 1), ml.inf), tol), 2)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.diff(u), ml.diff(v))))
    N = ml.ml_setfield(N, 'bc', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 1), ml.ml_times(ml.ml_get(u, 0), ml.ml_get(v, 0.5)))))
    N = ml.ml_setfield(N, 'init', ml.ml_vertcat(1, 0))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(ml.ml_dispatch('matrix', ml.ml_dispatch('linearize', N), 3), 1), 8), 3)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), 1), ml.inf), tol), 4)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.diff(u), ml.ml_add(ml.ml_add(ml.diff(v), ml.ml_times(v, ml.sum(u))), ml.ml_get(u, 0.3)))))
    N = ml.ml_setfield(N, 'bc', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 1), ml.ml_times(ml.ml_get(u, 0), ml.ml_get(v, 0.5)))))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(ml.ml_dispatch('matrix', ml.ml_dispatch('linearize', N), 3), 1), 8), 5)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), 1), ml.inf), tol), 6)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.sum(u))))
    N = ml.ml_setfield(N, 'bc', 'periodic')
    rhs = chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))))
    u = ml.ml_mldivide(N, rhs)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), rhs), ml.inf), tol), 7)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech), 8)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.sum(u))))
    N = ml.ml_setfield(N, 'bc', 'periodic')
    rhs = chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))))
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', 'coeffs')
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), rhs), ml.inf), tol), 9)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech), 10)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_inufft.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_inufft(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    x = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.eps
    ml.rng(0)
    count = 1
    for N in ml.ml_iter(ml.ml_horzcat(ml.ml_power(10, ml.ml_colon(0, 3)), 4000)):
        omega = ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))
        omega = ml.ml_add(omega, ml.ml_mtimes(0.4, ml.rand(N, 1)))
        F = ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), N), ml.ml_transpose(omega)))
        c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
        exact = ml.ml_mldivide(F, c)
        fast = chebfun.inufft(c, omega, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
        count = ml.ml_add(count, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.inufft, c, omega, 1)
    fast = _out_0
    plan = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(fast, ml.ml_get(plan, c))), 0), count)
    count = ml.ml_add(count, 1)
    for N in ml.ml_iter(ml.ml_horzcat(ml.ml_power(10, ml.ml_colon(0, 3)), 4000)):
        x = ml.ml_ctranspose(ml.linspace(0, 1, ml.ml_add(N, 1)))
        x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        x = ml.ml_add(x, ml.ml_mrdivide(ml.ml_mtimes(0.2, ml.rand(N, 1)), N))
        F = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), x), ml.ml_colon(0, ml.ml_sub(N, 1))))
        c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
        exact = ml.ml_mldivide(F, c)
        fast = chebfun.inufft(c, x, 2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
        count = ml.ml_add(count, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.inufft, c, x, 2)
    fast = _out_0
    plan = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(fast, ml.ml_get(plan, c))), 0), count)
    count = ml.ml_add(count, 1)
    N = 100
    x = ml.ml_ctranspose(ml.linspace(0, 1, ml.ml_add(N, 1)))
    x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
    x = ml.ml_add(x, ml.ml_mrdivide(ml.ml_mtimes(0.2, ml.rand(N, 1)), N))
    F = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), x), ml.ml_colon(0, ml.ml_sub(N, 1))))
    c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
    exact = ml.ml_mldivide(F, c)
    fast = chebfun.inufft(c, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
    count = ml.ml_add(count, 1)
    return pass_

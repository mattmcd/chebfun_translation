"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_nufft.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_nufft(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    x = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.eps
    ml.rng(0)
    count = 1
    for N in ml.ml_iter(ml.ml_power(10, ml.ml_colon(0, 4))):
        omega = ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))
        omega = ml.ml_add(omega, ml.ml_mrdivide(ml.ml_mtimes(1.2, ml.rand(N, 1)), N))
        c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
        exact = nudft1(c, omega)
        fast = chebfun.nufft(c, omega, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
        count = ml.ml_add(count, 1)
    N = 50
    omega = ml.ml_mtimes(N, ml.randn(1, N))
    c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
    F = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_transpose(ml.ml_mrdivide(ml.ml_colon(0, ml.ml_sub(N, 1)), N))), omega))
    f = chebfun.nufft(c, ml.ml_transpose(omega), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(F, c))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
    count = ml.ml_add(count, 1)
    for N in ml.ml_iter(ml.ml_power(10, ml.ml_colon(0, 4))):
        x = ml.ml_ctranspose(ml.linspace(0, 1, ml.ml_add(N, 1)))
        x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        x = ml.ml_add(x, ml.ml_mrdivide(1.2, N))
        c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
        exact = nudft2(c, x)
        fast = chebfun.nufft(c, x)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
        count = ml.ml_add(count, 1)
    N = 50
    x = ml.ml_mtimes(100, ml.rand(N, 1))
    c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
    F = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), x), ml.ml_colon(0, ml.ml_sub(N, 1))))
    f = chebfun.nufft(c, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(F, c))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(300, N), tol), ml.norm(c, 1))), count)
    count = ml.ml_add(count, 1)
    for N in ml.ml_iter(ml.ml_power(10, ml.ml_colon(0, 4))):
        omega = ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))
        omega = ml.ml_add(omega, ml.ml_mrdivide(ml.ml_mtimes(1.2, ml.rand(N, 1)), N))
        x = ml.ml_ctranspose(ml.linspace(0, 1, ml.ml_add(N, 1)))
        x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        x = ml.ml_add(x, ml.ml_mrdivide(1.2, N))
        c = ml.ml_add(ml.rand(N, 1), ml.ml_mtimes(1j, ml.rand(N, 1)))
        exact = nudft3(c, x, omega)
        fast = chebfun.nufft(c, x, omega, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10000, N), tol), ml.norm(c, 1))), count)
        count = ml.ml_add(count, 1)
    n = 101
    m = 3
    x = ml.ml_ctranspose(ml.linspace(0, 1, ml.ml_add(m, 1)))
    x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
    x = ml.ml_add(x, ml.ml_mrdivide(1.01, m))
    c = ml.rand(n, 1)
    exact = nudft2(c, x)
    fast = chebfun.nufft(c, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, fast), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, tol), ml.norm(c, 1))), count)
    count = ml.ml_add(count, 1)
    return pass_

def nudft1(c: Any = _UNSET, omega: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    f = ml.zeros(ml.size(omega, 1), 1)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        f = ml.ml_set(f, ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_sub(j, 1)), ml.size(omega, 1)), ml.ml_transpose(omega))), c), j)
    return f

def nudft2(c: Any = _UNSET, x: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    f = ml.zeros(ml.size(x, 1), 1)
    omega = ml.ml_colon(0, ml.ml_sub(ml.size(c, 1), 1))
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        f = ml.ml_set(f, ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_get(x, j)), omega)), c), j)
    return f

def nudft3(c: Any = _UNSET, x: Any = _UNSET, omega: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    f = ml.zeros(ml.size(omega, 1), 1)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        f = ml.ml_set(f, ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_get(x, j)), ml.ml_transpose(omega))), c), j)
    return f

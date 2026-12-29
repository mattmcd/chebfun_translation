"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_BartelsStewart.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_BartelsStewart(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    n = 10
    ml.rng(0)
    A = ml.rand(n)
    B = ml.rand(n)
    C = ml.rand(n)
    D = ml.rand(n)
    X = ml.rand(n)
    E = ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(A, X), ml.ml_transpose(B)), ml.ml_mtimes(ml.ml_mtimes(C, X), ml.ml_transpose(D)))
    Y = chebop2.bartelsStewart(A, B, C, D, E, 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Y, X)), tol), 1)
    A = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    B = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    C = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    D = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    X = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    E = ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(A, X), ml.ml_transpose(B)), ml.ml_mtimes(ml.ml_mtimes(C, X), ml.ml_transpose(D)))
    Y = chebop2.bartelsStewart(A, B, C, D, E, 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Y, X)), ml.ml_mtimes(10, tol)), 2)
    tol = ml.ml_mtimes(1000, tol)
    n = 100
    ml.rng(0)
    A = ml.rand(n)
    B = ml.rand(n)
    C = ml.rand(n)
    D = ml.rand(n)
    X = ml.rand(n)
    E = ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(A, X), ml.ml_transpose(B)), ml.ml_mtimes(ml.ml_mtimes(C, X), ml.ml_transpose(D)))
    Y = chebop2.bartelsStewart(A, B, C, D, E, 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Y, X)), ml.ml_mtimes(10, tol)), 3)
    A = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    B = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    C = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    D = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    X = ml.ml_add(ml.rand(n), ml.ml_mtimes(1j, ml.rand(n)))
    E = ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(A, X), ml.ml_transpose(B)), ml.ml_mtimes(ml.ml_mtimes(C, X), ml.ml_transpose(D)))
    Y = chebop2.bartelsStewart(A, B, C, D, E, 0, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Y, X)), ml.ml_mtimes(10, tol)), 4)
    return pass_

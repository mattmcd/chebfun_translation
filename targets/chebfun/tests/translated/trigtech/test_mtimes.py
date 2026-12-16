"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.randn(), ml.ml_mtimes(1j, ml.randn()))
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))), ml.ml_empty(), pref)
    g = testclass.make()
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_mtimes(f, ml.ml_empty()))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(ml.ml_empty(), f))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(2, g))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(g, 2)))), 1)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))), ml.ml_empty(), pref)
    g1 = ml.ml_mtimes(alpha, f)
    g2 = ml.ml_mtimes(f, alpha)
    pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), 2)
    g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', g1)), ml.eps)), 3)
    g = ml.ml_mtimes(0, f)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)), 4)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    g1 = ml.ml_mtimes(alpha, f)
    g2 = ml.ml_mtimes(f, alpha)
    pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), 5)
    g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x)))))))()
    err = ml.abs(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), 6)
    g = ml.ml_mtimes(0, f)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)), 7)
    A = ml.randn(3, 3)
    g = ml.ml_mtimes(f, A)
    g_exact = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x)))), A)))()
    err = ml.abs(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 8)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 11), ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    g = ml.ml_mtimes(f, A)
    g_exact = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 11), ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x)))), A)))()
    err = ml.abs(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 9)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 11), ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    A = ml.ml_add(ml.randn(3, 3), ml.ml_mtimes(1j, ml.randn(3, 3)))
    g = ml.ml_mtimes(f, A)
    g_exact = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 11), ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x)))), A)))()
    err = ml.abs(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 10)
    try:
        f = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
        ml.disp(ml.ml_mtimes(ml.ml_horzcat(1, 2, 3), f))
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:mtimes:size')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), 11)
    try:
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)))))
        ml.disp(ml.ml_mtimes(f, ml.ml_vertcat(1, 2, 3)))
        pass_ = ml.ml_set(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:mtimes:size2')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), 12)
    try:
        g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x))))
        ml.disp(ml.ml_mtimes(f, g))
        pass_ = ml.ml_set(pass_, ml.false, 13)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Use .* to multiply TRIGTECH objects.'), 13)
    try:
        ml.disp(ml.ml_mtimes(f, ml.uint8(128)))
        pass_ = ml.ml_set(pass_, ml.false, 14)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'mtimes does not know how to multiply a TRIGTECH and a uint8.'), 14)
    return pass_

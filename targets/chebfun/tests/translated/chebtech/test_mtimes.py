"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.randn(), ml.ml_mtimes(1j, ml.randn()))
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        g = testclass.make()
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_mtimes(f, ml.ml_empty()))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(ml.ml_empty(), f))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(2, g))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(g, 2)))), n, 1)
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        g1 = ml.ml_mtimes(alpha, f)
        g2 = ml.ml_mtimes(f, alpha)
        pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), n, 2)
        g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.sin(x))))()
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g1)), ml.eps)), n, 3)
        g = ml.ml_mtimes(0, f)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)), n, 4)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        g1 = ml.ml_mtimes(alpha, f)
        g2 = ml.ml_mtimes(f, alpha)
        pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), n, 5)
        g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))))()
        err = ml.abs(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), n, 6)
        g = ml.ml_mtimes(0, f)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)), n, 7)
        A = ml.randn(3, 3)
        g = ml.ml_mtimes(f, A)
        g_exact = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)), A)))()
        err = ml.abs(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 8)
        try:
            f = testclass.make((lambda x: ml.exp(x)))
            ml.disp(ml.ml_mtimes(ml.ml_horzcat(1, 2, 3), f))
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mtimes:size')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), n, 9)
        try:
            f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
            ml.disp(ml.ml_mtimes(f, ml.ml_vertcat(1, 2, 3)))
            pass_ = ml.ml_set(pass_, ml.false, n, 10)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mtimes:size2')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), n, 10)
        try:
            g = testclass.make((lambda x: x))
            ml.disp(ml.ml_mtimes(f, g))
            pass_ = ml.ml_set(pass_, ml.false, n, 11)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Use .* to multiply CHEBTECH objects.'), n, 11)
        try:
            ml.disp(ml.ml_mtimes(f, ml.uint8(128)))
            pass_ = ml.ml_set(pass_, ml.false, n, 12)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'mtimes does not know how to multiply a CHEBTECH and a uint8.'), n, 12)
    return pass_

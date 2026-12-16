"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    seedRNG(7681)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ones(ml.size(x))), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.ones(ml.size(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.sin(ml.ml_mtimes(ml.pi, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = testclass.make((lambda x: ml.ml_sub(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), 1)), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.ml_sub(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(100, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.cos(ml.ml_mtimes(100, ml.sin(ml.ml_mtimes(ml.pi, x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    f = testclass.make((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    coeffs = ml.ml_transpose(ml.ml_horzcat(2, ml.ml_mtimes(0.25, 1j), 5, ml.ml_mtimes(ml.ml_neg(0.25), 1j)))
    f_exact = (lambda x: ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_mtimes(0.5, ml.sin(ml.ml_mtimes(ml.pi, x)))), 5))
    f = testclass.make(ml.ml_cell((ml.ml_empty(), coeffs)), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    coeffs = ml.ml_transpose(ml.ml_add(ml.ml_horzcat(2, ml.ml_mtimes(0.25, 1j), 5, ml.ml_mtimes(ml.ml_neg(0.25), 1j)), ml.ml_horzcat(ml.ml_mtimes(2, 1j), 0.25, ml.ml_mtimes(5, 1j), 0.25)))
    f_exact = (lambda x: ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_add(1, 1j)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_mtimes(0.5, ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_mtimes(5, ml.ml_add(1, 1j))))
    f = testclass.make(ml.ml_cell((ml.ml_empty(), coeffs)), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 7)
    err = ml.ml_sub(ml.feval(f, ml.ml_transpose(x)), ml.ml_get(f_exact, ml.ml_transpose(x)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(1, 1000)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 8)
    x_mtx = ml.reshape(x, ml.ml_horzcat(100, 10))
    err = ml.ml_sub(ml.feval(f, x_mtx), ml.ml_get(f_exact, x_mtx))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(100, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 9)
    x_3mtx = ml.reshape(x, ml.ml_horzcat(10, 10, 10))
    err = ml.ml_sub(ml.feval(f, x_3mtx), ml.ml_get(f_exact, x_3mtx))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(10, 10, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 10)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_times(ml.ml_neg(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    f_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_times(ml.ml_neg(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))))
    err = ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.max(ml.abs(err)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps))))), 11)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), ml.ml_empty(), pref)
    x2 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(0.25, 0.5, 0.75))
    fx = ml.feval(f, x2)
    f_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, ml.ml_neg(1), 1, ml.ml_neg(1), ml.exp(ml.ml_mtimes(ml.ml_neg(1j), ml.pi)), 1, ml.exp(ml.ml_mtimes(1j, ml.pi))), ml.ml_horzcat(ml.ml_mrdivide(ml.ml_horzcat(1, ml.sqrt(2), 1, 1, 0, ml.ml_neg(1)), ml.sqrt(2)), ml.exp(ml.ml_times(ml.ml_mtimes(1j, ml.pi), ml.ml_horzcat(0.25, 0.5, 0.75)))))
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, f_exact)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))))), 12)
    f_exact = (lambda t: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.pi, 1j), t)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), t))))
    f = chebfun(f_exact, 'trig', 'trunc', 4)
    t = ml.ml_mrdivide(1, 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, t), ml.ml_get(f_exact, t)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 13)
    f = chebfun(ml.ml_add(1, 1j), 'trig')
    out = ml.ml_get(f, ml.ml_horzcat(0.3, 0.4))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(out, ml.ml_horzcat(ml.ml_add(1, 1j), ml.ml_add(1, 1j))), ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 14)
    return pass_

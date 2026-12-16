"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_feval.m via matlab-backends (NumPy)."""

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

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(7681)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_sub(ml.exp(x), 1)), ml.ml_empty(), pref)
        f_exact = (lambda x: ml.ml_sub(ml.exp(x), 1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        f_exact = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(1e4, x))), ml.ml_empty(), pref)
        f_exact = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(2e4, ml.ml_dispatch('vscale', f)), ml.eps)), n, 3)
        z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))
        f = testclass.make((lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))(), ml.ml_empty(), pref)
        f_exact = (lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))()
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 4)
        err = ml.ml_sub(ml.feval(f, ml.ml_transpose(x)), ml.ml_get(f_exact, ml.ml_transpose(x)))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(1, 1000)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), n, 5)
        x_mtx = ml.reshape(x, ml.ml_horzcat(100, 10))
        err = ml.ml_sub(ml.feval(f, x_mtx), ml.ml_get(f_exact, x_mtx))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(100, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), n, 6)
        x_3mtx = ml.reshape(x, ml.ml_horzcat(10, 10, 10))
        err = ml.ml_sub(ml.feval(f, x_3mtx), ml.ml_get(f_exact, x_3mtx))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(10, 10, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), n, 7)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x)))), ml.ml_empty(), pref)
        f_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x))))
        err = ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.max(ml.abs(err)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps))))), n, 8)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
        x2 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(0.25, 0.5, 0.75))
        fx = ml.feval(f, x2)
        f_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, ml.ml_neg(1), 1, ml.ml_neg(1), ml.exp(ml.ml_neg(ml.pi)), 1, ml.exp(ml.pi)), ml.ml_horzcat(ml.ml_mrdivide(ml.ml_horzcat(1, ml.sqrt(2), 1, 1, 0, ml.ml_neg(1)), ml.sqrt(2)), ml.exp(ml.ml_times(ml.pi, ml.ml_horzcat(0.25, 0.5, 0.75)))))
        pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, f_exact)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))))), n, 9)
    return pass_

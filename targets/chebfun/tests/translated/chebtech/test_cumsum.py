"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_cumsum.m via matlab-backends (NumPy)."""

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

def test_cumsum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_sub(ml.exp(x), 1)), ml.ml_empty(), pref)
        F = ml.cumsum(f)
        F_ex = (lambda x: ml.ml_sub(ml.exp(x), x))
        err = ml.std(ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x)))
        tol = ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', F)), ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), n, 1)
        f = testclass.make((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        F = ml.cumsum(f)
        F_ex = (lambda x: ml.atan(x))
        err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
        tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), n, 2)
        f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(1e4, x))), ml.ml_empty(), pref)
        F = ml.cumsum(f)
        F_ex = (lambda x: ml.ml_mrdivide(ml.sin(ml.ml_mtimes(1e4, x)), 1e4))
        err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
        tol = ml.ml_mtimes(ml.ml_mtimes(5e4, ml.ml_dispatch('vscale', F)), ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), n, 3)
        z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))
        f = testclass.make((lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))(), ml.ml_empty(), pref)
        F = ml.cumsum(f)
        F_ex = (lambda z=z: (lambda t: ml.ml_mrdivide(ml.cosh(ml.ml_mtimes(t, z)), z)))()
        err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
        tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), n, 4)
        f = testclass.make((lambda x: ml.ml_power(ml.sin(ml.ml_mtimes(4, x)), 2)), ml.ml_empty(), pref)
        F = testclass.make((lambda x: ml.ml_sub(ml.ml_mtimes(0.5, x), ml.ml_mtimes(0.0625, ml.sin(ml.ml_mtimes(8, x))))), ml.ml_empty(), pref)
        G = ml.cumsum(f)
        err = ml.ml_sub(G, F)
        tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', G)), ml.eps)
        values = err.coeffs2vals(ml.ml_getfield(err, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(values), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(G, ml.ml_neg(1))), tol))), n, 5)
        f = testclass.make((lambda x: ml.ml_add(ml.ml_times(ml.ml_times(x, ml.ml_sub(x, 1)), ml.sin(x)), 1)), ml.ml_empty(), pref)
        g = ml.diff(ml.cumsum(f))
        err = ml.ml_sub(ml.feval(f, x), ml.feval(g, x))
        tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(100, tol)), n, 6)
        h = ml.cumsum(ml.diff(f))
        err = ml.ml_sub(ml.feval(f, x), ml.feval(h, x))
        tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(h, ml.ml_neg(1))), tol))), n, 7)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x)))), ml.ml_empty(), pref)
        F_exact = testclass.make((lambda x: ml.ml_horzcat(ml.ml_neg(ml.cos(x)), ml.ml_mrdivide(ml.ml_power(x, 3), 3), ml.ml_mrdivide(ml.exp(ml.ml_mtimes(1j, x)), 1j))), ml.ml_empty(), pref)
        F = ml.cumsum(f)
        err = ml.std(ml.ml_sub(ml.feval(F, x), ml.feval(F_exact, x)))
        tol = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', F), ml.eps)))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), tol)) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol)))), n, 8)
    return pass_

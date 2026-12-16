"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    testclass = trigtech()
    k = 2
    a = 0
    f = testclass.make((lambda a=a, k=k: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(ml.ml_mtimes(k, ml.pi), ml.ml_sub(x, a))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k, 1), ml.pi), ml.ml_sub(x, a))))))(), ml.ml_empty(), pref)
    F = ml.cumsum(f)
    F_ex = (lambda a=a, k=k: (lambda x: ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, a)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.pi), ml.ml_sub(x, a)))), ml.ml_mtimes(2, ml.ml_add(ml.pi, ml.ml_mtimes(ml.ml_mtimes(2, k), ml.pi))))))()
    err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), 1)
    k = 200
    a = 0.17
    f = testclass.make((lambda a=a, k=k: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(ml.ml_mtimes(k, ml.pi), ml.ml_sub(x, a))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k, 1), ml.pi), ml.ml_sub(x, a))))))(), ml.ml_empty(), pref)
    F = ml.cumsum(f)
    F_ex = (lambda a=a, k=k: (lambda x: ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, a)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.pi), ml.ml_sub(x, a)))), ml.ml_mtimes(2, ml.ml_add(ml.pi, ml.ml_mtimes(ml.ml_mtimes(2, k), ml.pi))))))()
    err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), 2)
    k1 = 5
    a1 = ml.ml_neg(0.33)
    k2 = 40
    a2 = 0.17
    f = testclass.make((lambda a1=a1, a2=a2, k1=k1, k2=k2: (lambda x: ml.ml_add(ml.ml_times(ml.sin(ml.ml_mtimes(ml.ml_mtimes(k1, ml.pi), ml.ml_sub(x, a1))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k1, 1), ml.pi), ml.ml_sub(x, a1)))), ml.ml_times(ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.ml_mtimes(k2, ml.pi), ml.ml_sub(x, a2)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k2, 1), ml.pi), ml.ml_sub(x, a2)))))))(), ml.ml_empty(), pref)
    F = ml.cumsum(f)
    F_ex = (lambda a1=a1, a2=a2, k1=k1, k2=k2: (lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k1), 1), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, a1)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k1), 1), ml.pi), ml.ml_sub(x, a1)))), ml.ml_mtimes(2, ml.ml_add(ml.pi, ml.ml_mtimes(ml.ml_mtimes(2, k1), ml.pi)))), ml.ml_mrdivide(ml.ml_mtimes(1j, ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k2), 1), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, a2)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k2), 1), ml.pi), ml.ml_sub(x, a2))))), ml.ml_mtimes(2, ml.ml_add(ml.pi, ml.ml_mtimes(ml.ml_mtimes(2, k2), ml.pi)))))))()
    err = ml.ml_sub(ml.feval(F, x), ml.ml_get(F_ex, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(F, ml.ml_neg(1))), tol))), 3)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    g = ml.diff(ml.cumsum(f))
    err = ml.ml_sub(ml.feval(f, x), ml.feval(g, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(100, tol)), 4)
    h = ml.cumsum(ml.diff(f))
    err = ml.ml_sub(ml.feval(f, x), ml.feval(h, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.std(err), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(h, ml.ml_neg(1))), tol))), 5)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))), ml.ml_empty(), pref)
    g = ml.diff(ml.cumsum(f))
    err = ml.ml_sub(ml.feval(f, x), ml.feval(g, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.max(ml.abs(err)), ml.ml_mtimes(100, tol))), 6)
    h = ml.cumsum(ml.diff(f))
    err = ml.ml_sub(ml.feval(f, x), ml.feval(h, x))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.std(err), tol))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.feval(h, ml.ml_neg(1))), tol)))), 7)
    f = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    try:
        g = ml.cumsum(f)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:cumsum:meanNotZero'), 8)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    try:
        g = ml.cumsum(f)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:cumsum:meanNotZero'), 9)
    return pass_

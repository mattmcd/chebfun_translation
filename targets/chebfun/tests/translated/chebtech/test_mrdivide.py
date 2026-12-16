"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_mrdivide.m via matlab-backends (NumPy)."""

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

def test_mrdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.isnan(ml.ml_mrdivide(f, 0)), n, 1)
        g = ml.ml_mrdivide(f, alpha)
        g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), alpha)))()
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 2)
        I = ml.eye(2)
        g = ml.ml_mrdivide(f, I)
        err = ml.ml_sub(ml.ml_mtimes(g, I), f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.feval(err, x)))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 3)
        A = ml.ml_horzcat(1, 1)
        g = ml.ml_mrdivide(f, A)
        g_exact = (lambda x: ml.ml_mrdivide(ml.ml_add(ml.sin(x), ml.cos(x)), 2))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 4)
        f = testclass.make((lambda x: ml.sin(x)))
        g = ml.ml_mrdivide(alpha, f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), alpha)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 5)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))
        g = ml.ml_mrdivide(ml.ml_horzcat(1, 1), f)
        g_exact = (lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 6)
        try:
            g = ml.ml_mrdivide(f, ml.ml_horzcat(1, 2, 3))
            pass_ = ml.ml_set(pass_, ml.false, n, 7)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mrdivide:size'), n, 7)
        try:
            f = testclass.make((lambda x: ml.sin(x)))
            g = testclass.make((lambda x: ml.cos(x)))
            h = ml.ml_mrdivide(f, g)
            pass_ = ml.ml_set(pass_, ml.false, n, 8)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mrdivide:chebtechDivChebtech'), n, 8)
        try:
            f = testclass.make((lambda x: ml.sin(x)))
            g = ml.ml_mrdivide(f, ml.true)
            pass_ = ml.ml_set(pass_, ml.false, n, 9)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mrdivide:badArg'), n, 9)
    return pass_

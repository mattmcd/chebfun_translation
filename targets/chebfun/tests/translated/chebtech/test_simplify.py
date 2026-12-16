"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_simplify.m via matlab-backends (NumPy)."""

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

def test_simplify(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    simptol = 1e-6
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make()
        g = ml.ml_dispatch('simplify', f)
        pass_ = ml.ml_set(pass_, ml.isequal(f, g), n, 1)
        f = testclass.make((lambda x: ml.sqrt(x)))
        g = ml.ml_dispatch('simplify', f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'ishappy'))) and ml.ml_bool(ml.isequal(f, g))), n, 2)
        f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(100, ml.ml_add(x, 0.1)))))
        g = ml.ml_dispatch('simplify', f, simptol)
        pass_ = ml.ml_set(pass_, ml.ml_ne(ml.abs(ml.ml_get(ml.ml_getfield(g, 'coeffs', False), ml.ml_end(ml.ml_getfield(g, 'coeffs', False), 0, 1))), 0), n, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(g), ml.length(f)), n, 4)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(g, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, simptol), ml.ml_dispatch('vscale', f))), n, 5)
        f1 = ml.ml_mtimes(1e-8, f)
        g1 = ml.ml_dispatch('simplify', f1, simptol)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_ge(ml.abs(ml.ml_getfield(g1, 'coeffs')), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', g1)))), n, 6)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g1), ml.length(g)), n, 7)
        f2 = ml.ml_mtimes(1e8, f)
        g2 = ml.ml_dispatch('simplify', f2, simptol)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_ge(ml.abs(ml.ml_getfield(g2, 'coeffs')), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', g2)))), n, 8)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g2), ml.length(g)), n, 9)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(100, ml.ml_add(x, 0.1))), ml.cos(ml.ml_mtimes(100, ml.ml_add(x, 0.1))), ml.exp(x))))
        g = ml.ml_dispatch('simplify', f, simptol)
        pass_ = ml.ml_set(pass_, ml.any(ml.ml_ne(ml.abs(ml.ml_get(ml.ml_getfield(g, 'coeffs', False), 1, ml.ML_COLON)), 0)), n, 10)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(g), ml.length(f)), n, 11)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(g, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_times(simptol, ml.ml_dispatch('vscale', f)))))), n, 12)
        f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(100, ml.ml_add(x, 0.1)))))
        g = ml.ml_dispatch('simplify', f, 1e20)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g), 1), n, 13)
        f = testclass.make((lambda x: ml.ml_mtimes(0, x)), ml.ml_empty(), ml.struct('fixedLength', 8))
        g = ml.ml_dispatch('simplify', f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_dispatch('iszero', g)) and ml.ml_bool(ml.ml_eq(ml.length(g), 1))), n, 14)
    return pass_

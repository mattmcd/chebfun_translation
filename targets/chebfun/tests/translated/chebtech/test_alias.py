"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_alias.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_alias(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        F = ml.sin
        f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
        k = 11
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), k))
        x = testclass.chebpts(k)
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), n, 1)
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), 2))
        exact_values = ml.sin(testclass.chebpts(2))
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, exact_values), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', g)), ml.eps)))), n, 2)
        F = ml.sin
        f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
        k = 11
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), k))
        x = testclass.chebpts(k)
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 3)
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), 2))
        y = testclass.chebpts(2)
        exact_values = ml.ml_horzcat(ml.sin(y), ml.ml_neg(ml.sin(y)))
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, exact_values), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), n, 4)
        F = (lambda x: ml.sin(ml.ml_mtimes(1000, x)))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
        k = 32
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), k))
        x = testclass.chebpts(k)
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 5)
        k = 100
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), k))
        x = testclass.chebpts(k)
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(1e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 6)
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), 2))
        y = testclass.chebpts(2)
        exact_values = ml.ml_horzcat(ml.sin(ml.ml_mtimes(1000, y)), ml.ml_neg(ml.sin(ml.ml_mtimes(1000, y))))
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, exact_values), ml.inf), ml.ml_mtimes(1e3, ml.eps)))), n, 7)
        F = (lambda x: ml.cos(ml.ml_mtimes(1000, x)))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), 1))
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(1, ml.ml_neg(1))), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), n, 8)
        g = f
        g = ml.ml_setfield(g, 'coeffs', testclass.alias(ml.ml_getfield(f, 'coeffs'), 2))
        y = testclass.chebpts(2)
        exact_values = ml.ml_horzcat(ml.cos(ml.ml_mtimes(1000, y)), ml.ml_neg(ml.cos(ml.ml_mtimes(1000, y))))
        values = testclass.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(g), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, exact_values), ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), n, 9)
    return pass_

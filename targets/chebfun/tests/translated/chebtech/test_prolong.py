"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_prolong.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_prolong(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        F = ml.sin
        f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
        g = ml.ml_dispatch('prolong', f, 1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_getfield(g, 'coeffs'), ml.inf), ml.ml_mtimes(10, ml.eps)))), n, 1)
        F = ml.sin
        f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
        g = ml.ml_dispatch('prolong', f, 1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_getfield(g, 'coeffs'), ml.inf), ml.ml_mtimes(10, ml.eps)))), n, 2)
        g = ml.ml_dispatch('prolong', f, ml.length(f))
        fvalues = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_get(fvalues, ml.ML_COLON), ml.ml_get(gvalues, ml.ML_COLON))), n, 3)
        k = 32
        g = ml.ml_dispatch('prolong', f, k)
        x = testclass.chebpts(k)
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 4)
        k = 100
        g = ml.ml_dispatch('prolong', f, k)
        x = testclass.chebpts(k)
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 5)
        F = (lambda x: ml.sin(ml.ml_mtimes(1000, x)))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
        g = ml.ml_dispatch('prolong', f, 1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_getfield(g, 'coeffs'), ml.inf), ml.ml_mtimes(1e2, ml.eps)))), n, 6)
        v = ml.ml_horzcat(1, 2, 3)
        f = testclass.make(v, ml.ml_empty(), pref)
        g = ml.ml_dispatch('prolong', f, 5)
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.repmat(ml.ml_horzcat(1, 2, 3), 5, 1)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 7)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_prolong.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_prolong(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    F = (lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make(F, ml.ml_empty(), pref)
    k = 101
    go = ml.ml_dispatch('prolong', f, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(go, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(go, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', go)), ml.eps)))), 1)
    k = 100
    ge = ml.ml_dispatch('prolong', f, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(ge, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(ge, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ge)), ml.eps)))), 2)
    k = 89
    g = ml.ml_dispatch('prolong', go, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 3)
    k = 88
    g = ml.ml_dispatch('prolong', go, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 4)
    k = 89
    g = ml.ml_dispatch('prolong', ge, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 5)
    k = 88
    g = ml.ml_dispatch('prolong', ge, k)
    x = testclass.trigpts(k)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'values'), ml.ml_get(F, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 6)
    g = ml.ml_dispatch('prolong', f, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(g, 1), 1), 7)
    F = (lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))))(), ml.ml_empty(), pref)
    k = 101
    g = ml.ml_dispatch('prolong', f, k)
    x = testclass.trigpts(k)
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.size(g, 1), k)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(values, ml.ml_horzcat(ml.ml_get(F, x), ml.ml_neg(ml.ml_get(F, x)))), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), 8)
    g = ml.ml_dispatch('prolong', f, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(g, 1), 1), 9)
    g = ml.ml_dispatch('prolong', f, ml.size(f, 1))
    fvalues = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
    gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_get(fvalues, ml.ML_COLON), ml.ml_get(gvalues, ml.ML_COLON))), 10)
    v = ml.ml_horzcat(1, 2, 3)
    f = testclass.make(v, ml.ml_empty(), pref)
    g = ml.ml_dispatch('prolong', f, 5)
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(values, ml.repmat(ml.ml_horzcat(1, 2, 3), 5, 1)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 11)
    return pass_

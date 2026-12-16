"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_add(ml.exp(ml.ml_mtimes(ml.ml_mtimes(20j, ml.pi), x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x))))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x))), ml.ml_empty(), pref)
    h = ml.real(f)
    g = ml.ml_dispatch('prolong', g, ml.length(h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.exp(ml.ml_mtimes(ml.ml_mtimes(20j, ml.pi), x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x)))), ml.ml_neg(ml.exp(ml.ml_mtimes(ml.ml_mtimes(10j, ml.pi), x))))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.ml_neg(ml.real(ml.exp(ml.ml_mtimes(ml.ml_mtimes(10j, ml.pi), x)))))), ml.ml_empty(), pref)
    h = ml.real(f)
    n = ml.max(ml.length(g), ml.length(h))
    g = ml.ml_dispatch('prolong', g, n)
    h = ml.ml_dispatch('prolong', h, n)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 2)
    f = ml.ml_mtimes(1j, testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(30, ml.pi), x))), ml.ml_empty(), pref))
    g = ml.real(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(g, 'coeffs')), 1)) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0))), 3)
    f = ml.ml_mtimes(1j, testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.ml_mtimes(99, ml.pi), x)), ml.sin(ml.ml_mtimes(ml.ml_mtimes(99, ml.pi), x)), ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref))
    g = ml.real(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'coeffs')), ml.ml_horzcat(1, 3)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)))), 4)
    return pass_

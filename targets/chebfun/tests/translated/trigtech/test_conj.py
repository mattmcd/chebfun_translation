"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_conj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conj(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_sub(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    h = ml.conj(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_neg(ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_sub(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    h = ml.conj(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_horzcat(ml.ml_getfield(g, 'coeffs'), ml.ml_neg(ml.ml_getfield(g, 'coeffs')))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 2)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_sub(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.pi, x)))))), ml.ml_empty(), pref)
    h = ml.conj(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 3)
    return pass_

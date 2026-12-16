"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_add(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(1j, ml.sin(x)))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.cos(x)), ml.ml_empty(), pref)
        h = ml.real(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(1j, ml.sin(x))), ml.ml_neg(ml.exp(ml.ml_mtimes(1j, x))))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.cos(x), ml.ml_neg(ml.real(ml.exp(ml.ml_mtimes(1j, x)))))), ml.ml_empty(), pref)
        h = ml.real(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 2)
        f = testclass.make((lambda x: ml.ml_mtimes(1j, ml.cos(x))), ml.ml_empty(), pref)
        g = ml.real(f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(g, 'coeffs')), 1)) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0))), n, 3)
        f = testclass.make((lambda x: ml.ml_mtimes(1j, ml.ml_horzcat(ml.cos(x), ml.sin(x), ml.exp(x)))), ml.ml_empty(), pref)
        g = ml.real(f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'coeffs')), ml.ml_horzcat(1, 3)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'coeffs'), 0)))), n, 4)
    return pass_

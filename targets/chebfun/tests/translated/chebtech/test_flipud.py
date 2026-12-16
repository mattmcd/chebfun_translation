"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_flipud(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.sin(ml.ml_add(x, 0.5))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.sin(ml.ml_add(ml.ml_neg(x), 0.5))), ml.ml_empty(), pref)
        h = ml.flipud(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'coeffs'), ml.ml_getfield(h, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_add(x, 0.5)), ml.exp(x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_add(ml.ml_neg(x), 0.5)), ml.exp(ml.ml_neg(x)))), ml.ml_empty(), pref)
        h = ml.flipud(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'coeffs'), ml.ml_getfield(h, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 2)
        f = testclass.make((lambda x: ml.sin(ml.ml_add(ml.ml_mtimes(1j, x), 0.5))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.sin(ml.ml_add(ml.ml_mtimes(ml.ml_neg(1j), x), 0.5))), ml.ml_empty(), pref)
        h = ml.flipud(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'coeffs'), ml.ml_getfield(h, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 3)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_add(x, 0.5)), ml.exp(ml.ml_mtimes(1j, x)))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_add(ml.ml_neg(x), 0.5)), ml.exp(ml.ml_mtimes(ml.ml_neg(1j), x)))), ml.ml_empty(), pref)
        h = ml.flipud(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'coeffs'), ml.ml_getfield(h, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 4)
    return pass_

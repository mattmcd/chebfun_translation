"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_hypot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_hypot(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_mtimes(3, ml.ml_horzcat(ml.ml_mtimes(1e300, x), ml.ml_mtimes(1e-300, x)))), pref)
    g = chebfun((lambda x: ml.ml_mtimes(4, ml.ml_horzcat(ml.ml_mtimes(1e300, x), ml.ml_mtimes(1e-300, x)))), pref)
    h = ml.hypot(f, g)
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    ff = ml.ml_mtimes(3, ml.ml_horzcat(ml.ml_mtimes(1e300, xx), ml.ml_mtimes(1e-300, xx)))
    gg = ml.ml_mtimes(4, ml.ml_horzcat(ml.ml_mtimes(1e300, xx), ml.ml_mtimes(1e-300, xx)))
    hh = ml.hypot(ff, gg)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(ml.feval(h, xx), hh), ml.inf), ml.ml_dispatch('vscale', h)), ml.ml_mtimes(10, ml.eps)), 1)
    pref = ml.ml_setfield(pref, 'splitting', 1)
    base_op = (lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.sign(ml.ml_sub(x, 0.1)), ml.abs(ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(3, x))), ml.ml_mrdivide(ml.pi, 16)), ml.ml_mrdivide(ml.pi, 8)))
    f = chebfun(base_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.1, 1), pref)
    g = ml.hypot(f, f)
    g_op = (lambda base_op=base_op: (lambda x: ml.hypot(ml.ml_get(base_op, x), ml.ml_get(base_op, x))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, xx), ml.ml_get(g_op, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', g)), ml.eps)), 2)
    return pass_

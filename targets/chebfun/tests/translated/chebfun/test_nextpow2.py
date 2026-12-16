"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_nextpow2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_nextpow2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    if ml.ml_bool(ml.verLessThan('matlab', '7.10')):
        mynextpow2 = nextpow2Vectorized
    else:
        mynextpow2 = ml.nextpow2
    f = chebfun(ml.ml_cell((1, 3, 4, 7, 9)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.25, 0.75, 1), pref)
    g = ml.nextpow2(f)
    g_exact = chebfun(ml.ml_cell((0, 2, 2, 3, 4)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.25, 0.75, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.feval(g_exact, x)), ml.Inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 1)
    f = chebfun((lambda x: ml.ml_add(4, ml.ml_mtimes(3, ml.sin(x)))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    g = ml.nextpow2(f, pref)
    g_exact = (lambda mynextpow2=mynextpow2: (lambda x: ml.ml_get(mynextpow2, ml.ml_add(4, ml.ml_mtimes(3, ml.sin(x))))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = chebfun(ml.ml_horzcat(1, 3, 4, 7, 9), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    g = ml.nextpow2(f)
    g_exact = chebfun(ml.ml_horzcat(0, 2, 2, 3, 4), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    err = ml.ml_sub(ml.feval(g, x), ml.feval(g_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f_op = (lambda x: ml.ml_add(4, ml.ml_mtimes(3, ml.ml_horzcat(ml.sin(x), ml.sin(x)))))
    f = chebfun((lambda x: ml.ml_add(4, ml.ml_mtimes(3, ml.ml_horzcat(ml.sin(x), ml.sin(x))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    g = ml.nextpow2(f, pref)
    g_exact = (lambda f_op=f_op, mynextpow2=mynextpow2: (lambda x: ml.ml_get(mynextpow2, ml.ml_get(f_op, x))))()
    err = ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    return pass_

def nextpow2Vectorized(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    for n in ml.ml_iter(ml.ml_colon(1, ml.numel(x), 1)):
        y = ml.ml_set(y, ml.nextpow2(ml.ml_get(x, n)), n)
    return y

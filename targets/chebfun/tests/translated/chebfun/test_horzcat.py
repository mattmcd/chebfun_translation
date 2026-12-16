"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_horzcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_horzcat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    g = chebfun(ml.cos, ml.ml_horzcat(ml.ml_neg(1), 0.5, 1))
    h = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    Q = ml.ml_horzcat(1, f)
    Q_exact = (lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), ml.sin(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 1)
    Q = ml.ml_horzcat(f, f)
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 2)
    Q = ml.ml_horzcat(f, g)
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(Q), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 3)
    Q = ml.ml_horzcat(f, g, h)
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(Q), 3)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 4)
    Q = ml.ml_horzcat(f, f)
    Q = ml.ml_horzcat(Q, f)
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x), ml.sin(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(Q), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)))), 5)
    f = chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), 'trig')
    g = chebfun('x')
    h = ml.ml_horzcat(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(h), 2)) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_horzcat(h, h)), 4))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_get(h, ml.ML_COLON, 1)), 7)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_get(h, ml.ML_COLON, 2))), 8)
    x = chebfun('x', pref)
    f = ml.ml_horzcat(ml.ml_transpose(x), ml.ml_horzcat(0, 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(1, 3))))), 9)
    return pass_

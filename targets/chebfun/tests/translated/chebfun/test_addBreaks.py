"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_addBreaks.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_addBreaks(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = ml.ml_dispatch('addBreaks', f, ml.ml_horzcat(ml.ml_neg(0.25), 0.25))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), ml.ml_neg(0.25), 0, 0.25, 0.5, 1))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(g, x)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = ml.ml_dispatch('addBreaks', f, ml.ml_horzcat(ml.ml_neg(0.25), 0.25))
    err = ml.ml_sub(ml.feval(f, x), ml.feval(g, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), ml.ml_neg(0.25), 0, 0.25, 0.5, 1))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 2)
    return pass_

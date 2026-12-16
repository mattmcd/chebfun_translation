"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_repmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_repmat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    Q = ml.repmat(f, 1, 3)
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x), ml.sin(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)), 1)
    Q = ml.repmat(f, ml.ml_horzcat(1, 3))
    Q_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x), ml.sin(x)))
    err = ml.ml_sub(ml.feval(Q, xr), ml.ml_get(Q_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)), 2)
    return pass_

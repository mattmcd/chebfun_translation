"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_volt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_volt(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    K = (lambda u, v: ml.exp(ml.ml_neg(ml.ml_power(ml.ml_sub(u, v), 2))))
    f = chebfun(ml.sin, pref)
    F = ml.ml_dispatch('volt', K, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(F, 0.5), ml.ml_neg(0.013808570536509))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(F), 0.334612395278957)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)), 2)
    try:
        F2 = ml.ml_dispatch('volt', K, f, 1)
        pass_ = ml.ml_set(pass_, 1, 3)
    except Exception:
        pass_ = ml.ml_set(pass_, 0, 3)
    return pass_

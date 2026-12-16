"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_diag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 6))
    tol = 1e-15
    f = ml.sin(x)
    g = ml.cos(ml.ml_mtimes(4, x))
    D = ml.diag(f)
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(D, g), ml.ml_times(f, g)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 4, 6))
    g = ml.cos(ml.ml_mtimes(4, x))
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(D, g), ml.ml_times(f, g)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 4, 6))
    f = ml.sin(x)
    g = ml.cos(ml.ml_mtimes(4, x))
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(D, g), ml.ml_times(f, g)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 3)
    return pass_

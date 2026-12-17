"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_ultra2ultra.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
ultra2ultra = LazySymbol('chebfun_target.translated.ultra2ultra', 'ultra2ultra')
ultracoeffs = LazySymbol('chebfun_target.translated.ultracoeffs', 'ultracoeffs')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ultra2ultra(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.eps)
    f = chebfun(ml.exp, pref)
    lam1 = 0.6
    lam2 = 0.7
    c1 = ultracoeffs(f, lam1)
    c2 = ultracoeffs(f, lam2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ultra2ultra(c1, lam1, lam2), c2)), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ultra2ultra(c2, lam2, lam1), c1)), tol), 2)
    f = chebfun((lambda x: ml.exp(ml.ml_mtimes(1j, x))), ml.ml_horzcat(0, 3), pref)
    lam1 = 0.6
    lam2 = 0.7
    c1 = ultracoeffs(f, lam1)
    c2 = ultracoeffs(f, lam2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ultra2ultra(c1, lam1, lam2), c2)), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ultra2ultra(c2, lam2, lam1), c1)), tol), 4)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_chebpolyval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
chebpolyval = LazySymbol('chebfun_target.translated.chebpolyval', 'chebpolyval')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpolyval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(42)
    tol = ml.ml_mtimes(10, ml.ml_getfield(pref, 'chebfuneps'))
    n = 10
    c = ml.rand(10, 2)
    x = ml.rand(3)
    fx1 = chebpolyval(c, x)
    T = chebpoly(ml.ml_colon(0, 9))
    Tc = ml.ml_mtimes(T, ml.flipud(c))
    fx2 = ml.feval(Tc, x)
    err = ml.norm(ml.ml_sub(fx1, fx2), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(n, tol)), 1)
    x = chebfun('x')
    f = chebpolyval(c, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, Tc), ml.inf), ml.ml_mtimes(n, tol)), 2)
    return pass_

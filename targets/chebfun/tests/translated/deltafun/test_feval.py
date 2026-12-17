"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(1337)
    f = bndfun(ml.sin)
    d = deltafun(f, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.feval(d, 0))) and ml.ml_bool(ml.ml_gt(ml.feval(d, 0), 0))), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.feval(ml.ml_neg(d), 0))) and ml.ml_bool(ml.ml_lt(ml.feval(ml.ml_neg(d), 0), 0))), 2)
    f = fun.constructor((lambda x: ml.sin(x)))
    d = deltafun(f, ml.struct('deltaMag', ml.ml_empty(), 'deltaLoc', ml.ml_empty()))
    x = ml.rand(1, 4)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(d, x)), ml.inf), 0), 2)
    x = ml.rand(1, 4)
    d = deltafun(f, ml.struct('deltaMag', ml.rand(1, 4), 'deltaLoc', x))
    pass_ = ml.ml_set(pass_, ml.all(ml.isinf(ml.feval(d, x))), 3)
    x = chebfun('x')
    d = ml.ml_dispatch('dirac', ml.ml_sub(x, 1))
    pass_ = ml.ml_set(pass_, ml.isinf(ml.feval(d, 1)), 4)
    val = ml.feval(ml.ml_neg(d), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(val)) and ml.ml_bool(ml.ml_lt(val, 0))), 5)
    pass_ = ml.ml_set(pass_, ml.isinf(ml.feval(d, 'right')), 6)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 'left'), 0), 7)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 1, 'left'), 0), 8)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 0, 'left'), 0), 9)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 0, 'right'), 0), 10)
    d = ml.diff(ml.ml_dispatch('heaviside', x))
    pass_ = ml.ml_set(pass_, ml.isinf(ml.feval(d, 0)), 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 'right'), 0), 12)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 'left'), 0), 13)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 0, 'left'), 0), 14)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.feval(d, 0, 'right'), 0), 15)
    return pass_

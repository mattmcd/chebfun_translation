"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    d = deltafun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.real(d)), 1)
    f = bndfun(ml.sin)
    d = deltafun(f, ml.struct('deltaMag', 1j, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.real(d), 'deltafun')), 2)
    h = ml.real(ml.ml_mtimes(1j, d))
    pass_ = ml.ml_set(pass_, ml.isa(h, 'deltafun'), 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(h, 'deltaMag'), ml.ml_neg(1)), 4)
    f = fun.constructor((lambda x: ml.exp(x)), ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)))
    A = ml.rand(4, 4)
    B = ml.rand(4, 4)
    d = deltafun(f, ml.struct('deltaMag', ml.ml_add(A, ml.ml_mtimes(1j, B)), 'deltaLoc', ml.ml_horzcat(ml.ml_neg(0.5), ml.ml_neg(0.25), 0, 1)))
    h = ml.real(d)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(h, 'deltaMag'), A))), 5)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = ml.ml_neg(4)
    b = 4
    f = fun.constructor((lambda x: ml.sin(x)), ml.struct('domain', ml.ml_horzcat(a, b)))
    mag = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(3, 3))))
    loc = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(1, 3))))
    df = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.chebcoeffs(f), ml.chebcoeffs(df))), 1)
    return pass_

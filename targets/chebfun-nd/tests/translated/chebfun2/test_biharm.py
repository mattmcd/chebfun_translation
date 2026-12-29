"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_biharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_biharm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    ff = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2.*y.^2')
    f = chebfun2(ff)
    fB = ml.ml_dispatch('biharm', f)
    gg = ml.ml_anon((lambda x, y: 8), '@(x,y)8')
    g = chebfun2(gg)
    pass_ = ml.ml_lt(ml.norm(ml.ml_sub(fB, g)), tol)
    return pass_

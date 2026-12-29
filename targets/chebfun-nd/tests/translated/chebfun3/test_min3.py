"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_min3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_min3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    a = 0.3
    b = ml.ml_neg(0.4322)
    c = ml.ml_neg(0.83343)
    f = chebfun3((lambda a=a, b=b, c=c: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, a), 2), ml.ml_power(ml.ml_sub(y, b), 2)), ml.ml_power(ml.ml_sub(z, c), 2))), '@(x,y,z)(x-a).^2+(y-b).^2+(z-c).^2'))())
    exactVal = 0
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'min3', f)
    val = _out_0
    pass_ = ml.ml_lt(ml.abs(ml.ml_sub(val, exactVal)), tol)
    return pass_

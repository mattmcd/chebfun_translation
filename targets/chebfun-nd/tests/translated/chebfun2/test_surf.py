"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_surf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_surf(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    pass_ = 1
    try:
        ml.surf(f)
        ml.surf(f, f)
        ml.surf(f, f, f)
        ml.surf(f, 'numpts', 10)
        ml.surf(x, y, f)
        ml.surf(x, y, f, 'edgecolor', 'r')
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = 0
    # command: close all
    return pass_

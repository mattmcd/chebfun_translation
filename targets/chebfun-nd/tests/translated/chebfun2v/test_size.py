"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(2, ml.inf, ml.inf))), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 1), 2), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 2), ml.inf), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 3), ml.inf), 4)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(F), ml.ml_horzcat(3, ml.inf, ml.inf))), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 1), 3), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 2), ml.inf), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.size(F, 3), ml.inf), 8)
    return pass_

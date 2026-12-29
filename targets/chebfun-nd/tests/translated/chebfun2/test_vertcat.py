"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vertcat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    g = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    F = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(f, g), F)), tol), 1)
    d = ml.ml_horzcat(ml.ml_neg(1), 0, ml.ml_neg(2), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), d)
    g = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), d)
    F = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(f, g), F)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(f, g), ml.ml_vertcat(f, g))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(f), f)), tol), 4)
    return pass_

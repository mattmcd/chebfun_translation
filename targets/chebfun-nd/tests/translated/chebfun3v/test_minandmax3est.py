"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_minandmax3est.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax3est(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3v()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_dispatch('minandmax3est', f)), 1)
    f = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(ml.ml_neg(2), 4, ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    mM = ml.ml_dispatch('minandmax3est', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(mM), 2), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(mM, ml.ml_horzcat(ml.ml_neg(2), 4))), tol), 3)
    f = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(ml.ml_neg(2), 4, 3, 17, ml.ml_neg(1), 42))
    mM = ml.ml_dispatch('minandmax3est', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(mM), 6), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(mM, ml.ml_horzcat(ml.ml_neg(2), 4, 3, 17, ml.ml_neg(1), 42))), tol), 5)
    return pass_

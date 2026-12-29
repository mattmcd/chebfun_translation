"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_max2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_max2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e7, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = chebfun(ml.ml_anon((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x)1+0*x'))
    h1 = ml.ml_dispatch('max2', f)
    h2 = ml.ml_dispatch('max2', f, ml.ml_empty())
    h3 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(1, 2))
    h4 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(2, 1))
    h5 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(1, 3))
    h6 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(3, 1))
    h7 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(2, 3))
    h8 = ml.ml_dispatch('max2', f, ml.ml_empty(), ml.ml_horzcat(3, 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, g)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, g)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h3, g)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h4, g)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h5, g)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h6, g)), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h7, g)), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h8, g)), tol), 8)
    return pass_

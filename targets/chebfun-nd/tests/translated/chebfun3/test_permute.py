"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_permute.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_permute(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(1, 2, 3)))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(1, 3, 2)))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(2, 1, 3)))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(2, 3, 1)))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(3, 1, 2)))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(3, 2, 1)))), tol), 6)
    dom = ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 0, ml.ml_neg(ml.pi), ml.pi)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.cos(x), ml.sin(y)), ml.ml_mtimes(1j, z))), '@(x,y,z)cos(x).*sin(y)+1i*z'), dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(1, 2, 3)))), tol), 7)
    g132 = chebfun3(ml.ml_anon((lambda x, z, y: ml.ml_add(ml.ml_times(ml.cos(x), ml.sin(y)), ml.ml_mtimes(1j, z))), '@(x,z,y)cos(x).*sin(y)+1i*z'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(1), 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g132, ml.permute(f, ml.ml_horzcat(1, 3, 2)))), tol), 8)
    g312 = chebfun3(ml.ml_anon((lambda z, x, y: ml.ml_add(ml.ml_times(ml.cos(x), ml.sin(y)), ml.ml_mtimes(1j, z))), '@(z,x,y)cos(x).*sin(y)+1i*z'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(3), 4, ml.ml_neg(1), 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g312, ml.permute(f, ml.ml_horzcat(3, 1, 2)))), tol), 9)
    g213 = chebfun3(ml.ml_anon((lambda y, x, z: ml.ml_add(ml.ml_times(ml.cos(x), ml.sin(y)), ml.ml_mtimes(1j, z))), '@(y,x,z)cos(x).*sin(y)+1i*z'), ml.ml_horzcat(ml.ml_neg(1), 0, ml.ml_neg(3), 4, ml.ml_neg(ml.pi), ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g213, ml.permute(f, ml.ml_horzcat(2, 1, 3)))), tol), 10)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_std.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_std(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(y, z))), '@(x,y,z)x.^2+y.*z'))
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(y, 2), ml.ml_times(x, z))), '@(x,y,z)y.^2+x.*z'))
    f3 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(z, 2), ml.ml_times(x, y))), '@(x,y,z)z.^2+x.*y'))
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.sqrt(ml.ml_mrdivide(4, 45))), '@(x,y)sqrt(4/45)'))
    h1 = ml.std(f1)
    h2 = ml.std(f1, ml.ml_empty(), 1)
    h3 = ml.std(f2, ml.ml_empty(), 2)
    h4 = ml.std(f3, ml.ml_empty(), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, exact)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, exact)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h3, exact)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h4, exact)), tol), 4)
    return pass_

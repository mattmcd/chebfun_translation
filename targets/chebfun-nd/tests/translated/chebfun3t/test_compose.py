"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3t/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3t(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1)), '@(x,y,z)cos(x.*y.*z)+sin(x.*y.*z)+y-.1'))
    exact = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1), ml.sin(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4)), ml.ml_add(z, 0.8))))), '@(x,y,z)(cos(x.*y.*z)+sin(x.*y.*z)+y-.1).*sin((x-.1).*(y+.4).*(z+.8))')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, chebfun3t((lambda f=f: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(f, x, y, z), ml.sin(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4)), ml.ml_add(z, 0.8))))), '@(x,y,z)f(x,y,z).*sin((x-.1).*(y+.4).*(z+.8))'))()))), tol), 1)
    exact = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1))), '@(x,y,z)sin(cos(x.*y.*z)+sin(x.*y.*z)+y-.1)')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sin(f))), tol), 2)
    exact = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1))), '@(x,y,z)cos(cos(x.*y.*z)+sin(x.*y.*z)+y-.1)')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cos(f))), tol), 3)
    exact = ml.ml_anon((lambda x, y, z: ml.sinh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1))), '@(x,y,z)sinh(cos(x.*y.*z)+sin(x.*y.*z)+y-.1)')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sinh(f))), tol), 4)
    exact = ml.ml_anon((lambda x, y, z: ml.cosh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1))), '@(x,y,z)cosh(cos(x.*y.*z)+sin(x.*y.*z)+y-.1)')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cosh(f))), tol), 5)
    exact = ml.ml_anon((lambda x, y, z: ml.tanh(ml.ml_neg(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1)))), '@(x,y,z)tanh(-(cos(x.*y.*z)+sin(x.*y.*z)+y-.1))')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.tanh(ml.ml_neg(f)))), tol), 6)
    exact = ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(ml.ml_times(ml.ml_times(x, y), z))), y), 0.1))), '@(x,y,z)exp(cos(x.*y.*z)+sin(x.*y.*z)+y-.1)')
    g = chebfun3t((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.exp(f))), tol), 7)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(ml.ml_mtimes(10, x), y), z))), '@(x,y,z)sin(10*x.*y.*z)'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(1), 1, ml.ml_neg(3), ml.ml_neg(1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(f, f), f), ml.ml_mtimes(3, f))), ml.ml_mtimes(100, tol)), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2))), tol), 9)
    return pass_

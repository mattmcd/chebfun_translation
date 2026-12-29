"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    j = 1
    dom = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(2), 2), ml.ml_horzcat(ml.ml_neg(1), ml.pi, 0, ml.ml_mtimes(2, ml.pi), ml.ml_neg(ml.pi), ml.pi))
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
    gg = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(x, y), z), ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)x+y+z+x.*y.*z')
    for k in ml.ml_iter(ml.ml_colon(1, ml.size(dom, 1))):
        f = chebfun3(ff, ml.ml_get(dom, k, ml.ML_COLON))
        g = chebfun3(gg, ml.ml_get(dom, k, ml.ML_COLON))
        FplusG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z)+gg(x,y,z)'))(), ml.ml_get(dom, k, ml.ML_COLON))
        tolk = ml.ml_mtimes(ml.norm(ml.ml_get(dom, k, ml.ML_COLON), ml.inf), tol)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(f, g), FplusG)), tolk), j)
        j = ml.ml_add(j, 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    g = ml.ml_add(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), ml.rank(f)), 4)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = ml.ml_add(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.rank(g), ml.rank(f)), 5)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(1e-10, x)), '@(x,y,z)1e-10*x'))
    g = ml.ml_add(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), ml.rank(f)), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('vscale', g), 2e-10)), tol), 7)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(1e100, x)), '@(x,y,z)1e100*x'))
    g = ml.ml_add(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), ml.rank(f)), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_dispatch('vscale', g), 2e100)), 2e100), 2e-2), 9)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, y))))), '@(x,y,z)sin(pi*x).*cos(pi*(x+y))')
    f = chebfun3(ff)
    g = chebfun3(ff, 'trig')
    fmg = ml.ml_sub(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(fmg), tol), 10)
    return pass_

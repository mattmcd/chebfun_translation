"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_diffz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diffz(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    j = 1
    ff = ml.ml_cell((ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.sin(z))), '@(x,y,z)cos(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(ml.ml_times(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)x.^2+x.*y.^2.*z.^3')))
    ffz = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.cos(z))), '@(x,y,z)cos(x).*exp(y).*cos(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), y), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.*y.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(3, x), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)3*x.*y.^2.*z.^2')))
    ffzz = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(ml.cos(x)), ml.exp(y)), ml.sin(z))), '@(x,y,z)-cos(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(ml.ml_power(x, 2)), ml.ml_power(y, 2)), ml.cos(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.^2.*y.^2.*cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(6, x), ml.ml_power(y, 2)), z)), '@(x,y,z)6*x.*y.^2.*z')))
    dom = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(3), 1, ml.ml_neg(1), 2, 3, 5))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ff))):
        for r in ml.ml_iter(ml.ml_colon(1, ml.size(dom, 1))):
            f = chebfun3(ml.ml_cell_get(ff, jj), ml.ml_get(dom, r, ml.ML_COLON))
            fz = chebfun3(ml.ml_cell_get(ffz, jj), ml.ml_get(dom, r, ml.ML_COLON))
            fzz = chebfun3(ml.ml_cell_get(ffzz, jj), ml.ml_get(dom, r, ml.ML_COLON))
            dz = ml.ml_dispatch('diffz', f, 1)
            dz2 = ml.ml_dispatch('diffz', f, 2)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dz, fz)), tol), j)
            j = ml.ml_add(j, 1)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dz2, fzz)), tol), j)
            j = ml.ml_add(j, 1)
    return pass_

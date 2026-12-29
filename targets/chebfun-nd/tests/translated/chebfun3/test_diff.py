"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    j = 1
    ff = ml.ml_cell((ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.sin(z))), '@(x,y,z)cos(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(ml.ml_times(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)x.^2+x.*y.^2.*z.^3')))
    ffx = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(ml.sin(x)), ml.exp(y)), ml.sin(z))), '@(x,y,z)-sin(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(y), z), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-y.*z.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_mtimes(2, x), ml.ml_times(ml.ml_power(y, 2), ml.ml_power(z, 3)))), '@(x,y,z)2*x+y.^2.*z.^3')))
    ffy = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.sin(z))), '@(x,y,z)cos(x).*exp(y).*sin(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), z), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.*z.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(2, x), y), ml.ml_power(z, 3))), '@(x,y,z)2*x.*y.*z.^3')))
    ffz = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(x), ml.exp(y)), ml.cos(z))), '@(x,y,z)cos(x).*exp(y).*cos(z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), y), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-x.*y.*sin(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(3, x), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)3*x.*y.^2.*z.^2')))
    dom = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(3), 1, ml.ml_neg(1), 2, 3, 5))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ff))):
        for r in ml.ml_iter(ml.ml_colon(1, ml.size(dom, 1))):
            f = chebfun3(ml.ml_cell_get(ff, jj), ml.ml_get(dom, r, ml.ML_COLON))
            fx = chebfun3(ml.ml_cell_get(ffx, jj), ml.ml_get(dom, r, ml.ML_COLON))
            fy = chebfun3(ml.ml_cell_get(ffy, jj), ml.ml_get(dom, r, ml.ML_COLON))
            fz = chebfun3(ml.ml_cell_get(ffz, jj), ml.ml_get(dom, r, ml.ML_COLON))
            dx = ml.diff(f, 1, 1)
            dy = ml.diff(f, 1, 2)
            dz = ml.diff(f, 1, 3)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dx, fx)), tol), j)
            j = ml.ml_add(j, 1)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dy, fy)), tol), j)
            j = ml.ml_add(j, 1)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dz, fz)), tol), j)
            j = ml.ml_add(j, 1)
    jj = 3
    f = chebfun3(ml.ml_cell_get(ff, jj), ml.ml_get(dom, r, ml.ML_COLON))
    err = ml.norm(ml.ml_sub(ml.diff(f), ml.diff(f, 1, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(f, 1), ml.diff(f, 1, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(f, 2), ml.diff(f, 2, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, ml.ml_mtimes(100, tol)), j)
    j = ml.ml_add(j, 1)
    err = ml.norm(ml.ml_sub(ml.diff(f, 2, 2), ml.diff(ml.diff(f, 1, 2), 1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), j)
    return pass_

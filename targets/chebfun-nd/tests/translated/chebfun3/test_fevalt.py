"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_fevalt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fevalt(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y))), ml.sin(ml.ml_times(z, x)))), '@(x,y,z)cos(x)+sin(x.*y)+sin(z.*x)')
    f = chebfun3(ff)
    seedRNG(42)
    x = ml.rand(10, 1)
    y = ml.rand(10, 1)
    z = ml.rand(10, 1)
    F = ml.ml_dispatch('fevalt', f, x, y, z)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    Fexact = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Fexact, ml.ML_COLON), ml.ml_get(F, ml.ML_COLON))), ml.ml_mtimes(tol, ml.ml_dispatch('vscale', f))), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_mrdivide(ml.ml_neg(ml.pi), 3), ml.ml_mrdivide(ml.pi, 3), ml.ml_neg(2), 0)
    f = chebfun3(ff, dom)
    x = chebpts(20, ml.ml_get(dom, ml.ml_colon(1, 2)))
    y = chebpts(20, ml.ml_get(dom, ml.ml_colon(3, 4)))
    z = chebpts(20, ml.ml_get(dom, ml.ml_colon(5, 6)))
    F = ml.ml_dispatch('fevalt', f, x, y, z)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    Fexact = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Fexact, ml.ML_COLON), ml.ml_get(F, ml.ML_COLON))), ml.ml_mtimes(tol, ml.ml_dispatch('vscale', f))), 2)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3(ff, 'trig')
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 20))
    y = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 20))
    z = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 20))
    F = ml.ml_dispatch('fevalt', f, x, y, z)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    Fexact = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(Fexact, ml.ML_COLON))), ml.ml_mtimes(tol, ml.ml_dispatch('vscale', f))), 3)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_equiFlag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_equiFlag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)cos(x+y+z)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), 100)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    T = ml.ml_get(ff, xx, yy, zz)
    f = chebfun3(ff, dom)
    g = chebfun3(T, dom, 'equi')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1, ml.ml_neg(3), 0)
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), 100)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    T = ml.ml_get(ff, xx, yy, zz)
    f = chebfun3(ff, dom)
    g = chebfun3(T, dom, 'equi')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 2)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1, ml.ml_neg(3), 0)
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, ml.ml_mtimes(2, y)), ml.ml_mtimes(3, z)))), '@(x,y,z)cos(x+2*y+3*z)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), 100)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    T = ml.ml_get(ff, xx, yy, zz)
    f = chebfun3(ff, dom)
    g = chebfun3(T, dom, 'equi')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 3)
    h = 1e-2
    dom = ml.ml_horzcat(ml.ml_sub(1, h), ml.ml_add(1, h), ml.ml_sub(1, ml.ml_mtimes(2, h)), ml.ml_add(1, ml.ml_mtimes(2, h)), ml.ml_sub(1, ml.ml_mtimes(3, h)), ml.ml_add(1, ml.ml_mtimes(3, h)))
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, ml.ml_mtimes(2, y)), ml.ml_mtimes(3, z)))), '@(x,y,z)cos(x+2*y+3*z)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), 100)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    T = ml.ml_get(ff, xx, yy, zz)
    f = chebfun3(ff, dom)
    g = chebfun3(T, dom, 'equi')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 4)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_equiOption.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_equiOption(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(x, y))), '@(x,y)cos(x+y)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    A = ml.ml_get(f, xx, yy)
    g = chebfun2(A, dom, 'equi')
    h = chebfun2(f, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, g)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1)
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(x, y))), '@(x,y)cos(x+y)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    A = ml.ml_get(f, xx, yy)
    g = chebfun2(A, dom, 'equi')
    h = chebfun2(f, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, g)), tol), 2)
    dom = ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(2), 1)
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(x, ml.ml_mtimes(2, y)))), '@(x,y)cos(x+2*y)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    A = ml.ml_get(f, xx, yy)
    g = chebfun2(A, dom, 'equi')
    h = chebfun2(f, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, g)), tol), 3)
    h = 1e-3
    dom = ml.ml_horzcat(ml.ml_sub(1, h), ml.ml_add(1, h), ml.ml_sub(1, ml.ml_mtimes(2, h)), ml.ml_add(1, ml.ml_mtimes(2, h)))
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(x, ml.ml_mtimes(2, y)))), '@(x,y)cos(x+2*y)')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 100)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 100)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    A = ml.ml_get(f, xx, yy)
    g = chebfun2(A, dom, 'equi')
    h = chebfun2(f, dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, g)), tol), 4)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_ctorsyntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebpts2 = LazySymbol('chebfun_nd.translated.chebpts2', 'chebpts2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ctorsyntax(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    pass_ = ml.ml_set_cow(pass_, 1, 1)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(x)+sin(x.*y)')
    fstr = 'cos(x) + sin(x.*y)'
    try:
        chebfun2(f)
        chebfun2(fstr)
        chebfun2(f, ml.ml_horzcat(ml.ml_neg(1), 1, 1, 2))
        chebfun2(f, ml.ml_horzcat(ml.ml_neg(1), 0), ml.ml_horzcat(2, 3))
        chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    domain = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    _out_0, _out_1 = ml.ml_call_nargout(2, chebpts2, 10, 15, domain)
    xx = _out_0
    yy = _out_1
    g = chebfun2(ml.ml_get(f, xx, yy), domain)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
    m = _out_0
    n = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15))), 2)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    g = chebfun2(f, ml.ml_horzcat(10, 15))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
    m = _out_0
    n = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15))), 3)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    g = chebfun2(f, ml.ml_horzcat(10, 15), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
    m = _out_0
    n = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15))), 4)
    pass_ = ml.ml_set_cow(pass_, ml.any(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1))), 5)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    g = chebfun2(f, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), 1), 6)
    return pass_

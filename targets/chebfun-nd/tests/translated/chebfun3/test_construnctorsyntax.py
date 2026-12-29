"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_construnctorsyntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_construnctorsyntax() -> Any:
    pass_ = ml.ml_empty()
    pass_ = ml.ml_set_cow(pass_, 1, 1)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)cos(x)+sin(x.*y.*z)')
    fstr = 'cos(x) + sin(x.*y.*z)'
    try:
        chebfun3(f)
        chebfun3(fstr)
        chebfun3(f, ml.ml_horzcat(ml.ml_neg(1), 1, 1, 2, 0, 2))
        chebfun3(f, ml.ml_horzcat(ml.ml_neg(1), 0), ml.ml_horzcat(2, 3))
        chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(x, ml.cos(z))), '@(x,y,z)x+cos(z)'))
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, 2, 5)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, 10, 15, 5, dom)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    vals = ml.ml_get(ff, xx, yy, zz)
    g = chebfun3(vals, dom)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, g)
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15)))) and ml.ml_bool(ml.ml_eq(p, 5))), 2)
    g = chebfun3(ff, ml.ml_horzcat(10, 15, 5))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, g)
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15)))) and ml.ml_bool(ml.ml_eq(p, 5))), 3)
    g = chebfun3(ff, ml.ml_horzcat(10, 15, 5), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, g)
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15)))) and ml.ml_bool(ml.ml_eq(p, 5))), 4)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))), 5)
    g = chebfun3(ff, ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1), ml.ml_horzcat(10, 15, 5))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, g)
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 10)) and ml.ml_bool(ml.ml_eq(n, 15)))) and ml.ml_bool(ml.ml_eq(p, 5))), 6)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))), 7)
    f = chebfun3(ff)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rX_f = _out_0
    rY_f = _out_1
    rZ_f = _out_2
    g = chebfun3(ff, 'rank', ml.ml_horzcat(ml.ml_sub(rX_f, 1), ml.ml_sub(rY_f, 1), ml.ml_sub(rZ_f, 1)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, g)
    rX_g = _out_0
    rY_g = _out_1
    rZ_g = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(rX_g, rX_f)) and ml.ml_bool(ml.ml_lt(rY_g, rY_f)))) and ml.ml_bool(ml.ml_lt(rZ_g, rZ_f))), 8)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1))), 9)
    f = chebfun3(ff, ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rX_f = _out_0
    rY_f = _out_1
    rZ_f = _out_2
    g = chebfun3(ff, 'rank', ml.ml_horzcat(ml.ml_sub(rX_f, 1), ml.ml_sub(rY_f, 1), ml.ml_sub(rZ_f, 1)), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, g)
    rX_g = _out_0
    rY_g = _out_1
    rZ_g = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(rX_g, rX_f)) and ml.ml_bool(ml.ml_lt(rY_g, rY_f)))) and ml.ml_bool(ml.ml_lt(rZ_g, rZ_f))), 10)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))), 11)
    g = chebfun3(ff, ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1), 'rank', ml.ml_horzcat(5, 6, 7))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, g)
    rX_g = _out_0
    rY_g = _out_1
    rZ_g = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(rX_g, rX_f)) and ml.ml_bool(ml.ml_lt(rY_g, rY_f)))) and ml.ml_bool(ml.ml_lt(rZ_g, rZ_f))), 12)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(2), 1, ml.ml_neg(2), 1))), 13)
    pass_ = ml.ml_set_cow(pass_, 1, 14)
    try:
        chebfun3(f, 'classic')
        chebfun3(f, 'chebfun3f')
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 0, 14)
    return pass_

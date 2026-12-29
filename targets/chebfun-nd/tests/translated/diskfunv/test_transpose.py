"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_transpose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_transpose() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfunv()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_ctranspose(f)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_transpose(f)), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_add(x, 0.1), y))), '@(x,y)cos((x+.1).*y)'))
    u = ml.ml_dispatch('grad', f)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, ml.ml_ctranspose(u))
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_horzcat(ml.isinf(m), ml.isinf(n), ml.ml_eq(p, 2))), 3)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, ml.ml_transpose(u))
    m = _out_0
    n = _out_1
    p = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_horzcat(ml.isinf(m), ml.isinf(n), ml.ml_eq(p, 2))), 4)
    w = ml.ml_sub(ml.ml_ctranspose(u), ml.ml_transpose(u))
    ml.rng(10)
    th0 = ml.rand()
    r0 = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(w, th0, r0, 'polar')), tol), 5)
    v = ml.ml_transpose(u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, ml.ml_transpose(v))), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.isa(ml.ml_mtimes(ml.ml_ctranspose(u), u), 'diskfun'), 7)
    return pass_

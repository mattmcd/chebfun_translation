"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_chebpts2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpts2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    n = 10
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun2.chebpts2, n)
    xx1 = _out_0
    yy1 = _out_1
    x = chebpts(n, d)
    y = chebpts(n, d)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx2 = _out_0
    yy2 = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(xx1, xx2)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(yy1, yy2)), tol), 2)
    n = 10
    m = 7
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun2.chebpts2, n, m)
    xx1 = _out_0
    yy1 = _out_1
    x = chebpts(n, d)
    y = chebpts(m, d)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx2 = _out_0
    yy2 = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(xx1, xx2)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(yy1, yy2)), tol), 4)
    n = 10
    m = 7
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun2.chebpts2, n, m, ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(1), 2))
    xx1 = _out_0
    yy1 = _out_1
    x = chebpts(n, ml.ml_horzcat(ml.ml_neg(2), 1))
    y = chebpts(m, ml.ml_horzcat(ml.ml_neg(1), 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx2 = _out_0
    yy2 = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(xx1, xx2)), ml.ml_mtimes(10, tol)), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(yy1, yy2)), tol), 6)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_chebpts3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpts3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    n = 10
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, n)
    xx1 = _out_0
    yy1 = _out_1
    zz1 = _out_2
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebpts(n, dom)
    y = chebpts(n, dom)
    z = chebpts(n, dom)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx2 = _out_0
    yy2 = _out_1
    zz2 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(xx1, ml.ML_COLON), ml.ml_get(xx2, ml.ML_COLON))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(yy1, ml.ML_COLON), ml.ml_get(yy2, ml.ML_COLON))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(zz1, ml.ML_COLON), ml.ml_get(zz2, ml.ML_COLON))), tol), 3)
    m = 10
    n = 7
    p = 12
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, m, n, p)
    xx1 = _out_0
    yy1 = _out_1
    zz1 = _out_2
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebpts(m, dom)
    y = chebpts(n, dom)
    z = chebpts(p, dom)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx2 = _out_0
    yy2 = _out_1
    zz2 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(xx1, ml.ML_COLON), ml.ml_get(xx2, ml.ML_COLON))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(yy1, ml.ML_COLON), ml.ml_get(yy2, ml.ML_COLON))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(zz1, ml.ML_COLON), ml.ml_get(zz2, ml.ML_COLON))), tol), 6)
    dom = ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(1), 2, ml.ml_neg(5), ml.ml_neg(3))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, m, n, p, dom)
    xx1 = _out_0
    yy1 = _out_1
    zz1 = _out_2
    x = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
    y = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
    z = chebpts(p, ml.ml_get(dom, ml.ml_colon(5, 6)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx2 = _out_0
    yy2 = _out_1
    zz2 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(xx1, ml.ML_COLON), ml.ml_get(xx2, ml.ML_COLON))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(yy1, ml.ML_COLON), ml.ml_get(yy2, ml.ML_COLON))), tol), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(zz1, ml.ML_COLON), ml.ml_get(zz2, ml.ML_COLON))), tol), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 1, ml.ml_neg(1), 2, ml.ml_neg(5), ml.ml_neg(3))
    kind = 1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, m, n, p, dom, kind)
    xx1 = _out_0
    yy1 = _out_1
    zz1 = _out_2
    x = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), kind)
    y = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)), kind)
    z = chebpts(p, ml.ml_get(dom, ml.ml_colon(5, 6)), kind)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx2 = _out_0
    yy2 = _out_1
    zz2 = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(xx1, ml.ML_COLON), ml.ml_get(xx2, ml.ML_COLON))), tol), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(yy1, ml.ML_COLON), ml.ml_get(yy2, ml.ML_COLON))), tol), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(zz1, ml.ML_COLON), ml.ml_get(zz2, ml.ML_COLON))), tol), 12)
    return pass_

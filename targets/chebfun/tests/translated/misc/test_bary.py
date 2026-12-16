"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_bary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bary(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    xr_row = ml.ml_transpose(xr)
    xr_mtx = ml.reshape(xr, ml.ml_horzcat(100, 10))
    xr_3mtx = ml.reshape(xr, ml.ml_horzcat(10, 10, 10))
    tol = 1.0e-14
    p = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 4), ml.ml_mtimes(2, ml.ml_power(x, 3))), ml.ml_mtimes(3, ml.ml_power(x, 2))), ml.ml_mtimes(2, x)), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    err = ml.norm(ml.ml_sub(ml.ml_get(p, xr), bary(xr, ml.ml_get(p, xk), xk, vk)), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    err = ml.norm(ml.ml_sub(ml.ml_get(p, ml.ml_get(xr, 1)), bary(ml.ml_get(xr, 1), ml.ml_get(p, xk), xk, vk)), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16, 1)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    err = ml.norm(ml.ml_sub(ml.ml_get(p, xr), bary(xr, ml.ml_get(p, xk), xk, vk)), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    err = ml.norm(ml.ml_sub(ml.ml_get(p, ml.ml_get(xr, 1)), bary(ml.ml_get(xr, 1), ml.ml_get(p, xk), xk, vk)), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    difference = ml.ml_sub(ml.ml_get(p, xr_row), bary(xr_row, ml.ml_get(p, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    difference = ml.ml_sub(ml.ml_get(p, xr_mtx), bary(xr_mtx, ml.ml_get(p, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    difference = ml.ml_sub(ml.ml_get(p, xr_3mtx), bary(xr_3mtx, ml.ml_get(p, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 7)
    q1 = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 4), ml.ml_mtimes(2, ml.ml_power(x, 3))), ml.ml_mtimes(3, ml.ml_power(x, 2))), ml.ml_mtimes(2, x)), 1))
    q2 = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(2, ml.ml_power(x, 4)), ml.ml_mtimes(3, ml.ml_power(x, 3))), ml.ml_power(x, 2)), ml.ml_mtimes(5, x)), 2))
    q = (lambda q1=q1, q2=q2: (lambda x: ml.ml_horzcat(ml.ml_get(q1, x), ml.ml_get(q2, x))))()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    difference = ml.ml_sub(ml.ml_get(q, xr), bary(xr, ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 8)
    difference = ml.ml_sub(ml.ml_get(q, ml.ml_get(xr, 1)), bary(ml.ml_get(xr, 1), ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 9)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16, 1)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    difference = ml.ml_sub(ml.ml_get(q, xr), bary(xr, ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 10)
    difference = ml.ml_sub(ml.ml_get(q, ml.ml_get(xr, 1)), bary(ml.ml_get(xr, 1), ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, 16)
    xk = _out_0
    ignored = _out_1
    vk = _out_2
    difference = ml.ml_sub(ml.ml_get(q, xr_row), bary(xr_row, ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 12)
    difference = ml.ml_sub(ml.ml_get(q, xr_mtx), bary(xr_mtx, ml.ml_get(q, xk), xk, vk))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 13)
    try:
        x = chebpts(181)
        f = ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))))
        xx = ml.linspace(ml.ml_neg(1), 1, 100)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xx, xx)
        xx = _out_0
        yy = _out_1
        ff = bary(ml.ml_add(xx, ml.ml_mtimes(1j, yy)), f)
        pass_ = ml.ml_set(pass_, ml.true, 14)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.false, 14)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_cf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cf(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun(ml.exp, pref)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, 2)
    p = _out_0
    q = _out_1
    r = _out_2
    lam = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(lam, 0.045017)), 1e-4), 1)
    f = chebfun((lambda x: ml.exp(ml.ml_add(ml.ml_neg(1), ml.ml_mrdivide(x, 2)))), ml.ml_horzcat(0, 4), pref)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, 2)
    p = _out_0
    q = _out_1
    r = _out_2
    lam = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(lam, 0.045017)), 1e-4), 2)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    f = ml.cos(x)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'cf', f, 1, 1)
    p = _out_0
    q = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(p, 0.3), 0.77015046914)), 1e-4), 3)
    f = ml.abs(x)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'cf', f, 4, 4, 100)
    p = _out_0
    q = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q))), 0.05), 4)
    f = ml.exp(ml.exp(x))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cf', f, 0, 10)
    p = _out_0
    q = _out_1
    r = _out_2
    xx = ml.linspace(ml.ml_neg(1), 1, 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, xx), ml.ml_get(r, xx))), 1e-4), 5)
    f = chebfun(ml.exp, ml.ml_horzcat(2, 6), pref)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cf', f, 5, 5)
    p = _out_0
    q = _out_1
    r = _out_2
    xx = ml.linspace(2, 6, 100)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.ml_get(r, xx)), ml.inf), 1e-6), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, 2, 2)
    p = _out_0
    q = _out_1
    r = _out_2
    s = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(p), 3)) and ml.ml_bool(ml.ml_eq(ml.numel(q), 3)))) and ml.ml_bool(ml.ml_eq(ml.numel(r), 3)))) and ml.ml_bool(ml.ml_eq(ml.numel(s), 3))), 7)
    f = ml.ml_transpose(ml.ml_dispatch('cheb2quasi', f))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, 2, 2)
    p = _out_0
    q = _out_1
    r = _out_2
    s = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(p), 3)) and ml.ml_bool(ml.ml_eq(ml.numel(q), 3)))) and ml.ml_bool(ml.ml_eq(ml.numel(r), 3)))) and ml.ml_bool(ml.ml_eq(ml.numel(s), 3)))) and ml.ml_bool(ml.ml_getfield(ml.ml_get(p, 1, ml.ML_COLON), 'isTransposed')))) and ml.ml_bool(ml.ml_getfield(ml.ml_get(q, 1, ml.ML_COLON), 'isTransposed')))) and ml.ml_bool(ml.iscolumn(r)))) and ml.ml_bool(ml.iscolumn(s))), 8)
    return pass_

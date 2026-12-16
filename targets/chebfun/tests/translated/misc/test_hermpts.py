"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_hermpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
hermpts = LazySymbol('chebfun_target.translated.hermpts', 'hermpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_hermpts(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(pref, 'chebfuneps'))
    n = 42
    x = hermpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(ml.sqrt(ml.pi), 2))), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 5.660357581283058)), ml.ml_mtimes(10, tol)), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 17), 0.032202101288908)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 17), 0.311886101735772)), tol), 6)
    n = 251
    x = hermpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 7)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(ml.sqrt(ml.pi), 2))), ml.ml_mtimes(300, tol)))), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), ml.ml_neg(13.292221459334638))), ml.ml_mtimes(4, tol)), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 123), 0.117419270715955)), ml.ml_mtimes(10, tol)), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 123), 0.915560323259764)), ml.ml_mtimes(100, tol)), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts, n, 'prob')
    x2 = _out_0
    w2 = _out_1
    v2 = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_rdivide(x2, ml.sqrt(2))), ml.inf), tol), 12)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, ml.ml_rdivide(w2, ml.sqrt(2))), ml.inf), tol), 13)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts, n, 'phys')
    x3 = _out_0
    w3 = _out_1
    v3 = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(x, x3), ml.inf), 0), 14)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(w, w3), ml.inf), 0), 15)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_padeapprox.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
padeapprox = LazySymbol('chebfun_target.translated.padeapprox', 'padeapprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_padeapprox(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-10
    f = (lambda x: ml.ml_rdivide(ml.ml_sub(ml.ml_power(x, 4), 3), ml.ml_times(ml.ml_add(x, 3.2), ml.ml_sub(x, 2.2))))
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, padeapprox, f, 10, 10)
    r = _out_0
    a = _out_1
    b = _out_2
    mu = _out_3
    nu = _out_4
    poles = _out_5
    residues = _out_6
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(mu, 4)) and ml.ml_bool(ml.ml_eq(nu, 2)))) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(ml.sort(poles), ml.ml_vertcat(ml.ml_neg(3.2), 2.2)))), tol))), 1)
    c = ml.ml_horzcat(1, 1j)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, padeapprox, c, 0, 1)
    r = _out_0
    a = _out_1
    b = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(a, 1)), 1e-10)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(b, 2), ml.ml_neg(1j))), tol))), 2)
    f = (lambda x: ml.ml_rdivide(x, ml.ml_sub(1, x)))
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, padeapprox, f, 5, 6, ml.ml_empty(), 0.5)
    r = _out_0
    a = _out_1
    b = _out_2
    mu = _out_3
    nu = _out_4
    poles = _out_5
    residues = _out_6
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(mu, 1)) and ml.ml_bool(ml.ml_eq(nu, 1)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(a, ml.ml_vertcat(0, 1))), tol)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(b, ml.ml_vertcat(1, ml.ml_neg(1)))), tol)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(poles, 1)), tol)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_add(residues, 1)), tol))), 3)
    return pass_

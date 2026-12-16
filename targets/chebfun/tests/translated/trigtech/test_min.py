"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_min(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))), ml.ml_neg(ml.exp(1)), pref), 1)
    pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))), ml.ml_neg(1), pref), 2)
    pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.exp(ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, x)), 100)))), ml.ml_neg(ml.exp(1)), pref), 3)
    pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.exp(ml.ml_neg(ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, x)), 100))))), ml.ml_neg(1), pref), 4)
    pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(4), ml.pi), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(ml.ml_mrdivide(1, 3), ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))), ml.ml_mtimes(ml.ml_mrdivide(1, 5), ml.sin(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x)))), ml.ml_mtimes(ml.ml_mrdivide(1, 7), ml.sin(ml.ml_mtimes(ml.ml_mtimes(7, ml.pi), x)))), ml.ml_mtimes(ml.ml_mrdivide(1, 9), ml.sin(ml.ml_mtimes(ml.ml_mtimes(9, ml.pi), x)))))), ml.ml_neg(1.182328208857607), pref), 5)
    fun_op = (lambda x: ml.ml_neg(ml.ml_horzcat(ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)), ml.exp(ml.ml_neg(ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.32))), 100))))))
    f = testclass.make(fun_op, ml.ml_empty(), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    exact_min = ml.ml_neg(ml.ml_horzcat(ml.exp(1), 1, 1))
    fx = ml.ml_neg(ml.ml_horzcat(ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_get(x, 1))))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), ml.ml_get(x, 2))), ml.exp(ml.ml_neg(ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_get(x, 3), 0.32))), 100)))))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_min)), ml.ml_mtimes(100, ml.eps)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_min)), ml.ml_mtimes(10, ml.eps))))), 6)
    f = testclass.make((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), ml.ml_empty(), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    exact_min = 1j
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_min)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps))) or ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_add(y, exact_min)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)))), 7)
    return pass_

def test_spotcheck_min(testclass: Any = _UNSET, fun_op: Any = _UNSET, exact_min: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = testclass.make(fun_op, ml.ml_empty(), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    fx = ml.ml_get(fun_op, x)
    result = (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_min)), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_min)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))
    return result

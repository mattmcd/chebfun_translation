"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_max(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, (lambda x: ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1), ml.sec(ml.ml_sub(x, 0.2)))), 1.884217141925336, pref), n, 1)
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, (lambda x: ml.sin(ml.ml_mtimes(10, x))), 1, pref), n, 2)
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, ml.airy, ml.airy(ml.ml_neg(1)), pref), n, 3)
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, (lambda x: ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(1, ml.ml_power(x, 2)))), ml.ml_neg(0.5), pref), n, 4)
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, 0.25), 3), ml.cosh(x))), ml.ml_mtimes(ml.ml_mpower(0.75, 3), ml.cosh(1)), pref), n, 5)
        fun_op = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.airy(x), ml.ml_times(ml.ml_power(ml.ml_sub(x, 0.25), 3), ml.cosh(x))))
        f = testclass.make(fun_op, ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
        y = _out_0
        x = _out_1
        exact_max = ml.ml_horzcat(1, ml.airy(ml.ml_neg(1)), ml.ml_mtimes(ml.ml_mpower(0.75, 3), ml.cosh(1)))
        fx = ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, ml.ml_get(x, 1))), ml.airy(ml.ml_get(x, 2)), ml.ml_times(ml.ml_power(ml.ml_sub(ml.ml_get(x, 3), 0.25), 3), ml.cosh(ml.ml_get(x, 3))))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), ml.ml_mtimes(10, ml.eps)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), ml.ml_mtimes(10, ml.eps))))), n, 6)
        pass_ = ml.ml_set(pass_, test_spotcheck_max(testclass, (lambda x: ml.ml_times(ml.ml_sub(x, 0.2), ml.ml_add(ml.exp(ml.ml_mtimes(1j, ml.ml_sub(x, 0.2))), ml.ml_mtimes(1j, ml.sin(ml.ml_sub(x, 0.2)))))), ml.ml_add(ml.ml_neg(0.434829305372008), 2.236893806321343j), pref), n, 7)
        z = (lambda x: ml.ml_sub(ml.ml_power(ml.ml_add(ml.ml_sub(x, 0.3), 1j), 3), 2j))
        fun_op = (lambda z=z: (lambda x: ml.ml_horzcat(ml.sin(ml.ml_get(z, x)), ml.sinh(ml.ml_get(z, x)))))()
        f = testclass.make(fun_op, ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
        y = _out_0
        x = _out_1
        exact_max = ml.ml_horzcat(ml.ml_neg(10.017874927409903j), 3.626860407847019)
        fx = ml.ml_horzcat(ml.sin(ml.ml_get(z, ml.ml_get(x, 1))), ml.sinh(ml.ml_get(z, ml.ml_get(x, 2))))
        tol = ml.ml_mtimes(10, ml.max(ml.ml_dispatch('vscale', f), ml.eps))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), tol))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), n, 8)
    return pass_

def test_spotcheck_max(testclass: Any = _UNSET, fun_op: Any = _UNSET, exact_max: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = testclass.make(fun_op, ml.ml_empty(), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    fx = ml.ml_get(fun_op, x)
    result = (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))))
    return result

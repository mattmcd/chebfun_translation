"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_min(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_times(ml.ml_neg(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1)), ml.sec(ml.ml_sub(x, 0.2)))), ml.ml_neg(1.884217141925336), pref), n, 1)
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.sin(ml.ml_mtimes(10, x)))), ml.ml_neg(1), pref), n, 2)
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_neg(ml.airy(x))), ml.ml_neg(ml.airy(ml.ml_neg(1))), pref), n, 3)
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), 0.5, pref), n, 4)
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_times(ml.ml_neg(ml.ml_power(ml.ml_sub(x, 0.25), 3)), ml.cosh(x))), ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(0.75, 3)), ml.cosh(1)), pref), n, 5)
        fun_op = (lambda x: ml.ml_neg(ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.airy(x), ml.ml_times(ml.ml_power(ml.ml_sub(x, 0.25), 3), ml.cosh(x)))))
        f = testclass.make(fun_op, ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
        y = _out_0
        x = _out_1
        exact_max = ml.ml_neg(ml.ml_horzcat(1, ml.airy(ml.ml_neg(1)), ml.ml_mtimes(ml.ml_mpower(0.75, 3), ml.cosh(1))))
        fx = ml.ml_neg(ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, ml.ml_get(x, 1))), ml.airy(ml.ml_get(x, 2)), ml.ml_times(ml.ml_power(ml.ml_sub(ml.ml_get(x, 3), 0.25), 3), ml.cosh(ml.ml_get(x, 3)))))
        tol = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), tol))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), n, 6)
        pass_ = ml.ml_set(pass_, test_spotcheck_min(testclass, (lambda x: ml.ml_add(ml.ml_sub(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(.5j, ml.sin(x))), x)), ml.ml_sub(0.074968381369117, 0.319744137826069j), pref), n, 7)
        fun_op = (lambda x: ml.ml_horzcat(ml.ml_add(ml.ml_sub(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(.5j, ml.sin(x))), x), ml.ml_times(ml.ml_add(1, ml.ml_mtimes(0.5, ml.ml_power(ml.ml_sub(x, 0.1), 2))), ml.exp(ml.ml_mtimes(1j, x)))))
        f = testclass.make(fun_op, ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
        y = _out_0
        x = _out_1
        exact_max = ml.ml_horzcat(ml.ml_sub(0.074968381369117, 0.319744137826069j), ml.ml_add(0.995004165278026, 0.099833416646827j))
        fx = ml.ml_get(fun_op, x)
        fx = ml.ml_get(fx, ml.ml_horzcat(1, 4))
        tol = ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), tol))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), n, 8)
    return pass_

def test_spotcheck_min(testclass: Any = _UNSET, fun_op: Any = _UNSET, exact_min: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = testclass.make(fun_op, ml.ml_empty(), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    fx = ml.ml_get(fun_op, x)
    result = (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_min)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_min)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps))))
    return result

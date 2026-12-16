"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_max(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    pass_ = ml.ml_set(pass_, test_spotcheck_max((lambda x: ml.sin(ml.ml_mtimes(10, x))), data, 1, pref), 1)
    pass_ = ml.ml_set(pass_, test_spotcheck_max(ml.airy, data, 0.535656656015700, pref), 2)
    pass_ = ml.ml_set(pass_, test_spotcheck_max((lambda x: ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(1, ml.ml_power(x, 2)))), data, ml.ml_neg(0.02), pref), 3)
    pass_ = ml.ml_set(pass_, test_spotcheck_max((lambda x: ml.ml_times(ml.ml_power(ml.ml_mrdivide(x, 10), 3), ml.cosh(ml.ml_mrdivide(x, 10)))), data, ml.ml_mtimes(ml.ml_mpower(0.7, 3), ml.cosh(0.7)), pref), 4)
    fun_op = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.airy(x), ml.ml_times(ml.ml_power(ml.ml_mrdivide(x, 10), 3), ml.cosh(ml.ml_mrdivide(x, 10)))))
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    exact_max = ml.ml_horzcat(1, 0.535656656015700, ml.ml_mtimes(ml.ml_mpower(0.7, 3), ml.cosh(0.7)))
    fx = ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, ml.ml_get(x, 1))), ml.airy(ml.ml_get(x, 2)), ml.ml_times(ml.ml_power(ml.ml_mrdivide(ml.ml_get(x, 3), 10), 3), ml.cosh(ml.ml_mrdivide(ml.ml_get(x, 3), 10))))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), ml.ml_mtimes(10, tol)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), 5)
    pass_ = ml.ml_set(pass_, test_spotcheck_max((lambda x: ml.ml_times(ml.ml_mrdivide(x, 2), ml.ml_add(ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2))), ml.ml_mtimes(1j, ml.sin(ml.ml_mrdivide(x, 2)))))), data, ml.ml_sub(ml.ml_neg(3.277598405517787), 2.455482593827339j), pref), 6)
    fun_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_sub(x, 2), 2), 4), 1), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2)))), ml.ml_times(ml.ml_neg(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_add(x, 1), 2), 4), 1)), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2))))))
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    exact_max = ml.ml_horzcat(ml.ml_sub(ml.ml_neg(6.789310982858273), 2.543178400749744j), ml.ml_add(15.919763683943538, 5.963314870723537j))
    fx = ml.ml_horzcat(ml.ml_times(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_sub(ml.ml_get(x, 1), 2), 2), 4), 1), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(ml.ml_get(x, 1), 2)))), ml.ml_times(ml.ml_neg(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_add(ml.ml_get(x, 2), 1), 2), 4), 1)), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(ml.ml_get(x, 2), 2)))))
    tol = ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), ml.ml_mtimes(10, tol)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), 7)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(1, ml.Inf))
    op = (lambda x: ml.ml_times(x, ml.exp(ml.ml_neg(x))))
    f = unbndfun(op, data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    yExact = ml.exp(ml.ml_neg(1))
    xExact = 1
    errY = ml.ml_sub(y, yExact)
    errX = ml.ml_sub(x, xExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_horzcat(errY, errX), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.get(f, 'vscale'))), 8)
    return pass_

def test_spotcheck_max(fun_op: Any = _UNSET, data: Any = _UNSET, exact_max: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    fx = ml.ml_get(fun_op, x)
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.get(f, 'vscale')), ml.eps)
    result = (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), tol))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol))))
    return result

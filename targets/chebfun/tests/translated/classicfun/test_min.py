"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_min(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    singData = ml.ml_empty()
    singPref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    singPref = pref
    singPref = ml.ml_setfield(singPref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    pass_ = ml.ml_set(pass_, test_spotcheck_min((lambda x: ml.ml_neg(ml.sin(ml.ml_mtimes(10, x)))), data, ml.ml_neg(1), pref), 1)
    pass_ = ml.ml_set(pass_, test_spotcheck_min((lambda x: ml.ml_neg(ml.real(ml.airy(x)))), data, ml.ml_neg(0.535656656015700), pref), 2)
    pass_ = ml.ml_set(pass_, test_spotcheck_min((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), data, 0.02, pref), 3)
    pass_ = ml.ml_set(pass_, test_spotcheck_min((lambda x: ml.ml_times(ml.ml_neg(ml.ml_power(ml.ml_mrdivide(x, 10), 3)), ml.cosh(ml.ml_mrdivide(x, 10)))), data, ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(0.7, 3)), ml.cosh(0.7)), pref), 4)
    fun_op = (lambda x: ml.ml_neg(ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.real(ml.airy(x)), ml.ml_times(ml.ml_power(ml.ml_mrdivide(x, 10), 3), ml.cosh(ml.ml_mrdivide(x, 10))))))
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    exact_max = ml.ml_neg(ml.ml_horzcat(1, 0.535656656015700, ml.ml_mtimes(ml.ml_mpower(0.7, 3), ml.cosh(0.7))))
    fx = ml.ml_neg(ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, ml.ml_get(x, 1))), ml.airy(ml.ml_get(x, 2)), ml.ml_times(ml.ml_power(ml.ml_mrdivide(ml.ml_get(x, 3), 10), 3), ml.cosh(ml.ml_mrdivide(ml.ml_get(x, 3), 10)))))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_max)), ml.ml_mtimes(10, tol)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_max)), tol)))), 5)
    pass_ = ml.ml_set(pass_, test_spotcheck_min((lambda x: ml.ml_times(ml.ml_mrdivide(x, 2), ml.ml_add(ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2))), ml.ml_mtimes(1j, ml.sin(ml.ml_mrdivide(x, 2)))))), data, 0, pref), 6)
    fun_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_sub(x, 2), 2), 4), 1), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2)))), ml.ml_times(ml.ml_neg(ml.ml_add(ml.ml_mrdivide(ml.ml_power(ml.ml_add(x, 1), 2), 4), 1)), ml.exp(ml.ml_mtimes(1j, ml.ml_mrdivide(x, 2))))))
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    exact_min = ml.ml_horzcat(ml.exp(1j), ml.ml_neg(ml.exp(ml.ml_mrdivide(ml.ml_neg(1j), 2))))
    fx = ml.ml_get(fun_op, x)
    fx = ml.ml_get(fx, ml.ml_horzcat(1, 4))
    tol = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(y, exact_min)), ml.ml_mtimes(10, tol)))) and ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, exact_min)), ml.ml_mtimes(10, tol))))), 7)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi)))
    op = (lambda data=data: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_power(x, 3)))), ml.ml_sub(ml.ml_get(ml.ml_getfield(data, 'domain', False), 2), x))))()
    singData = data
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(0, ml.ml_neg(1)))
    f = unbndfun(op, singData, singPref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    yExact = ml.ml_neg(ml.Inf)
    xExact = ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)
    errX = ml.ml_sub(x, xExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(errX, ml.inf), ml.ml_mtimes(ml.eps, ml.get(f, 'vscale')))) and ml.ml_bool(ml.ml_eq(y, yExact))), 8)
    return pass_

def test_spotcheck_min(fun_op: Any = _UNSET, data: Any = _UNSET, exact_min: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, f)
    y = _out_0
    x = _out_1
    fx = ml.ml_get(fun_op, x)
    err1 = ml.abs(ml.ml_sub(y, exact_min))
    err2 = ml.abs(ml.ml_sub(fx, exact_min))
    tol = ml.ml_mtimes(ml.ml_mtimes(2e3, ml.get(f, 'vscale')), ml.eps)
    result = (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol)))
    return result

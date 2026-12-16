"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax(pref: Any = _UNSET) -> Any:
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
    pass_ = ml.ml_set(pass_, test_spotcheck_minmax((lambda x: ml.sin(ml.ml_mtimes(10, x))), data, ml.ml_neg(1), 1, pref), 1)
    pass_ = ml.ml_set(pass_, test_spotcheck_minmax((lambda x: ml.real(ml.airy(x))), data, 7.492128863997157e-07, 0.535656656015700, pref), 2)
    pass_ = ml.ml_set(pass_, test_spotcheck_minmax((lambda x: ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(1, ml.ml_power(x, 2)))), data, ml.ml_neg(1), ml.ml_neg(0.02), pref), 3)
    pass_ = ml.ml_set(pass_, test_spotcheck_minmax((lambda x: ml.ml_times(ml.ml_power(ml.ml_mrdivide(x, 10), 3), ml.cosh(ml.ml_mrdivide(x, 10)))), data, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(0.2), 3), ml.cosh(ml.ml_neg(0.2))), ml.ml_mtimes(ml.ml_mpower(0.7, 3), ml.cosh(0.7)), pref), 4)
    fun_op = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.real(ml.airy(x)), ml.ml_times(ml.ml_power(ml.ml_mrdivide(x, 10), 3), ml.cosh(ml.ml_mrdivide(x, 10)))))
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 7.492128863997157e-07, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(0.2), 3), ml.cosh(ml.ml_neg(0.2)))), ml.ml_horzcat(1, 0.535656656015700, ml.ml_mtimes(ml.ml_mpower(0.7, 3), ml.cosh(0.7))))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(y, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(100, ml.eps))), 5)
    pass_ = ml.ml_set(pass_, 1, 6)
    for k in ml.ml_iter(ml.ml_colon(1, ml.size(f, 2), 1)):
        fx = ml.ml_get(fun_op, ml.ml_get(x, ml.ML_COLON, k))
        ml.max(ml.ml_sub(ml.abs(ml.ml_get(fx, ml.ML_COLON, k)), ml.ml_get(y_exact, ml.ML_COLON, k)))
        if ml.ml_bool(ml.ml_gt(ml.max(ml.abs(ml.ml_sub(ml.ml_get(fx, ml.ML_COLON, k), ml.ml_get(y_exact, ml.ML_COLON, k)))), ml.ml_mtimes(10, ml.eps))):
            pass_ = ml.ml_set(pass_, 0, 6)
            break
    f = bndfun((lambda x: ml.ml_horzcat(ml.exp(ml.sin(ml.ml_mtimes(2, x))), ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(20, x))))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    vals = _out_0
    pos = _out_1
    f1 = bndfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(2, x)))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f1)
    vals1 = _out_0
    pos1 = _out_1
    f2 = bndfun((lambda x: ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(20, x)))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f2)
    vals2 = _out_0
    pos2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.abs(vals), ml.abs(ml.ml_horzcat(vals1, vals2))), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 7)
    pow = ml.ml_neg(0.5)
    op = (lambda data=data, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 1)), pow), ml.ml_power(ml.sin(x), 2))))()
    singData = data
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(pow, 0))
    pass_ = ml.ml_set(pass_, test_spotcheck_minmax(op, singData, 0, ml.Inf, singPref), 8)
    f = bndfun((lambda x: ml.ml_horzcat(ml.exp(ml.sin(ml.ml_mtimes(2, x))), ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(20, x))))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    vals = _out_0
    pos = _out_1
    f1 = bndfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(2, x)))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f1)
    vals1 = _out_0
    pos1 = _out_1
    f2 = bndfun((lambda x: ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(20, x)))), data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f2)
    vals2 = _out_0
    pos2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.abs(vals), ml.abs(ml.ml_horzcat(vals1, vals2))), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 9)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = unbndfun(op, data)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    vals = _out_0
    pos = _out_1
    vExact = ml.ml_vertcat(ml.ml_neg(0.6381726863389515), 0.6381726863389515)
    pExact = ml.ml_vertcat(ml.ml_neg(1.120906422778534), 1.120906422778534)
    errV = ml.ml_sub(vals, vExact)
    errP = ml.ml_sub(pos, pExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(errV, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(f, 'vscale')))) and ml.ml_bool(ml.ml_lt(ml.norm(errP, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.get(f, 'vscale'))))), 10)
    return pass_

def test_spotcheck_minmax(fun_op: Any = _UNSET, data: Any = _UNSET, exact_min: Any = _UNSET, exact_max: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = bndfun(fun_op, data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(exact_min, exact_max)
    fx = ml.ml_get(fun_op, x)
    result = (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(y, y_exact))), ml.ml_mtimes(100, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(fx, y_exact))), ml.ml_mtimes(10, ml.eps))))
    return result

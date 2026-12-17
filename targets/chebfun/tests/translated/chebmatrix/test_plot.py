"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_plot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plot(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    hfig = ml.figure('Visible', 'off')
    d = ml.ml_horzcat(ml.ml_neg(2), 2)
    I = operatorBlock.eye(d)
    D = operatorBlock.diff(d)
    x = chebfun((lambda x: x), d)
    M = operatorBlock.mult(ml.ml_power(x, 2))
    S = functionalBlock.sum(d)
    E = functionalBlock.eval(d)
    A = ml.ml_vertcat(ml.ml_horzcat(ml.ml_add(I, D), ml.abs(x), M), ml.ml_horzcat(S, 0, ml.ml_get(E, 2)), ml.ml_horzcat(D, ml.ml_power(x, 2), I))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A: (lambda : ml.plot(A)))()), 1)
    try:
        ml.loglog(A)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'loglog plot of infinite blocks is not supported.'), 2)
    try:
        ml.semilogx(A)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'semilogx plot of infinite blocks is not supported.'), 3)
    try:
        ml.semilogy(A)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'semilogy plot of infinite blocks is not supported.'), 4)
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    f = chebfun((lambda x: x), d)
    g = chebfun((lambda x: ml.exp(x)), d)
    A = ml.ml_vertcat(ml.ml_horzcat(f, g), ml.ml_horzcat(ml.ml_mtimes(2, f), ml.ml_mtimes(3, g)))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A: (lambda : ml.plot(A, '.-')))()), 5)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A: (lambda : ml.loglog(A)))()), 6)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A: (lambda : ml.semilogx(A)))()), 7)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A: (lambda : ml.semilogy(A)))()), 8)
    ml.close(hfig)
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(1j, ml.diff(u)))), ml.ml_horzcat(ml.ml_neg(1), 1), 0)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, N, 2)
    V = _out_0
    D = _out_1
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda V=V: (lambda : ml.plot(ml.real(V), '-', ml.imag(V), '--')))()), 9)
    return pass_

def doesNotCrash(fn: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    try:
        fn()
        pass_ = ml.true
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.false
    return pass_

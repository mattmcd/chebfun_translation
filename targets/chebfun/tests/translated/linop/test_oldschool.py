"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_oldschool.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_oldschool() -> Any:
    pass_ = ml.ml_empty()
    correct = ml.ml_empty()
    pref = ml.ml_empty()
    d = domain(ml.ml_neg(1), 1)
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.diff(d)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.eye(d)))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.diag(chebfun('x', ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1)))), d)))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.cumsum(d)))()), 4)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.sum(d)))()), 5)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.feval(d, 0, 'left')))()), 6)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda d=d: (lambda : ml.zeros(d)))()), 7)
    D = ml.diff(d)
    warnState = ml.warning('off', 'CHEBFUN:LINOP:feval:deprecated')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(D, 8), ml.ml_dispatch('matrix', D, 8, pref))), 2e-14), 8)
    ml.warning(warnState)
    A = ml.ml_mpower(D, 2)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'matrix', A, 10, pref)
    dummy1 = _out_0
    dummy2 = _out_1
    dummy3 = _out_2
    A0 = _out_3
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals, ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1))))
    z = _out_0
    e = _out_1
    s = _out_2
    dif = _out_3
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(e, ml.ml_get(d, 1)), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_mtimes(ml.ml_get(e, ml.ml_get(d, ml.ml_end(d, 0, 1))), D), 0)
    A1 = ml.ml_dispatch('matrix', A, 10, pref)
    correct = ml.cell2mat(A0)
    correct = ml.ml_set(correct, ml.ml_get(A1, ml.ml_colon(1, 2), ml.ML_COLON), ml.ml_horzcat(1, ml.ml_end(correct, 0, 2)), ml.ML_COLON)
    warnState = ml.warning('off', 'CHEBFUN:LINOP:feval:deprecated')
    Aold = ml.feval(A, 12, 'oldschool')
    ml.warning(warnState)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(correct, Aold)), 2e-14), 9)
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

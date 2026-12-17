"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_plotcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotcoeffs(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    hfig = ml.figure('Visible', 'off')
    d = ml.ml_horzcat(ml.ml_neg(2), 2)
    x = chebfun((lambda x: x), d)
    cm1 = ml.ml_vertcat(ml.sin(ml.ml_sub(x, 0.32)), ml.cos(ml.ml_mtimes(100, ml.ml_add(x, 0.3))), ml.ml_mtimes(3, ml.tanh(ml.ml_mtimes(50, ml.sin(ml.ml_sub(x, 0.2))))))
    cm2 = ml.ml_vertcat(ml.ml_horzcat(ml.sin(ml.ml_sub(x, 0.32)), ml.cos(ml.ml_mtimes(100, ml.ml_add(x, 0.3)))), ml.ml_horzcat(ml.ml_mtimes(3, ml.tanh(ml.ml_mtimes(50, ml.sin(ml.ml_sub(x, 0.2))))), ml.ml_mtimes(4, ml.sin(ml.ml_mtimes(40, ml.ml_add(x, 0.25))))))
    cm3 = ml.ml_vertcat(ml.sin(ml.ml_sub(x, 0.32)), ml.cos(ml.ml_mtimes(100, ml.ml_add(x, 0.3))), 3)
    cm4 = ml.ml_vertcat(ml.ml_horzcat(ml.sin(ml.ml_sub(x, 0.32)), 100), ml.ml_horzcat(3, ml.ml_mtimes(4, ml.sin(ml.ml_add(x, 0.25)))))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda cm1=cm1: (lambda : ml.ml_dispatch('plotcoeffs', cm1)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda cm2=cm2: (lambda : ml.ml_dispatch('plotcoeffs', cm2)))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda cm3=cm3: (lambda : ml.ml_dispatch('plotcoeffs', cm3)))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda cm4=cm4: (lambda : ml.ml_dispatch('plotcoeffs', cm4)))()), 4)
    ml.close(hfig)
    return pass_

def doesNotCrash(fn: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    try:
        fn()
        pass_ = ml.true
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.rethrow(ME)
        pass_ = ml.false
    return pass_

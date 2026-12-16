"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_comet3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_comet3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    fsr1 = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    fsr2 = chebfun(ml.cos, ml.ml_horzcat(ml.ml_neg(1), 0.5, 1), pref)
    fsr3 = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 1), pref)
    far1 = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    fqr1 = ml.ml_dispatch('cheb2quasi', far1)
    hfig = ml.figure('Visible', 'off')
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1, fsr2=fsr2, fsr3=fsr3: (lambda : ml.ml_dispatch('comet3', fsr1, fsr2, fsr3)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1: (lambda : ml.ml_dispatch('comet3', far1)))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.ml_dispatch('comet3', fqr1)))()), 3)
    ml.close(hfig)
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

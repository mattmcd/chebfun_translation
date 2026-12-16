"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_plotcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun(ml.sin, pref)
    g = chebfun(ml.ml_cell((ml.sin, ml.exp)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    F = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), pref)
    G = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    Q = ml.ml_dispatch('cheb2quasi', F)
    hfig = ml.figure('Visible', 'off')
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda f=f: (lambda : ml.ml_dispatch('plotcoeffs', f)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda g=g: (lambda : ml.ml_dispatch('plotcoeffs', g)))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda F=F: (lambda : ml.ml_dispatch('plotcoeffs', F)))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda G=G: (lambda : ml.ml_dispatch('plotcoeffs', G)))()), 4)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('plotcoeffs', Q)))()), 5)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda g=g: (lambda : ml.ml_dispatch('plotcoeffs', g, 'loglog')))()), 6)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda g=g: (lambda : ml.ml_dispatch('plotcoeffs', g, '.--')))()), 7)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), pref, 'trig')
    F = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), pref, 'trig')
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda f=f: (lambda : ml.ml_dispatch('plotcoeffs', f)))()), 8)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda F=F: (lambda : ml.ml_dispatch('plotcoeffs', F)))()), 9)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda f=f: (lambda : ml.ml_dispatch('plotcoeffs', f, 'loglog')))()), 10)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda f=f: (lambda : ml.ml_dispatch('plotcoeffs', f, '.--')))()), 11)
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

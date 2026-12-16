"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_waterfall.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_waterfall(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    hfig = ml.figure('Visible', 'off')
    Q = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.3))), ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.6))))), pref)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('waterfall', Q)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda : ml.ml_dispatch('waterfall', chebfun((lambda x: ml.ml_mtimes(0, x)))))), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('waterfall', ml.ml_transpose(Q))))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('waterfall', Q, ml.ml_horzcat(0, 0.3, 0.6))))()), 4)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('waterfall', ml.ml_dispatch('cheb2quasi', Q))))()), 5)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda Q=Q: (lambda : ml.ml_dispatch('waterfall', Q, 'LineWidth', 2, 'FaceAlpha', 0.5, 'FaceColor', 'r')))()), 6)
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

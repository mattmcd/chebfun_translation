"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_quiver.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_quiver(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    hfig = ml.figure('Visible', 'off')
    N = chebop(0, ml.ml_mtimes(10, ml.pi))
    N = ml.ml_setfield(N, 'op', (lambda t, y: ml.ml_add(ml.diff(y, 2), ml.sin(y))))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda N=N: (lambda : ml.quiver(N, ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(1), 1))))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda N=N: (lambda : ml.quiver(N, ml.ml_horzcat(0, 1, 0, 2), 'xpts', ml.ml_ctranspose(25), 'ypts', 25, 'scale', 0.4, 'normalize', ml.true)))()), 2)
    N = chebop((lambda t, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_sub(ml.diff(u), ml.ml_times(2, u)), ml.ml_times(u, v)), ml.ml_sub(ml.ml_add(ml.diff(v), v), ml.ml_times(u, v)))), ml.ml_horzcat(0, 4))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda N=N: (lambda : ml.quiver(N, ml.ml_horzcat(0, 2, 0, 4), 'normalize', ml.true, 'scale', 0.5, 'linewidth', 2)))()), 3)
    N = chebop((lambda t, u: ml.ml_sub(ml.diff(u), ml.ml_mtimes(ml.sin(t), u))))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda N=N: (lambda : ml.quiver(N, ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(1.2), ml.pi), ml.ml_mtimes(1.2, ml.pi), ml.ml_neg(1), 1))))()), 4)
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

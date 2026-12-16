"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_cummin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cummin(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    f = chebfun('exp(x)*sin(10*x)')
    g = ml.ml_dispatch('cummin', f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.min(ml.ml_sub(f, g))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.min(f), ml.min(g))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = chebfun('exp(1./(x+2))')
    g = ml.ml_dispatch('cummin', f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.max(ml.ml_sub(f, g))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f = ml.ml_ctranspose(f)
    g = ml.ml_dispatch('cummin', f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.max(ml.ml_sub(f, g))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    x = chebfun('x')
    f = ml.ml_horzcat(x, ml.ml_power(x, 2))
    try:
        g = ml.ml_dispatch('cummin', f)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:cummin:quasi'), 5)
    return pass_

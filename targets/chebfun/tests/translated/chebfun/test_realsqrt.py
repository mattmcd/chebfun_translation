"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_realsqrt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_realsqrt(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun('x', pref)
    try:
        ml.ml_dispatch('realsqrt', x)
        pass_ = ml.ml_set(pass_, ml.false, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realsqrt:complexRes'), 1)
    try:
        ml.ml_dispatch('realsqrt', ml.ml_mtimes(1j, ml.abs(x)))
        pass_ = ml.ml_set(pass_, ml.false, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realsqrt:complexRes'), 2)
    ml.ml_dispatch('realsqrt', ml.ml_power(x, 2))
    pass_ = ml.ml_set(pass_, ml.true, 3)
    ml.ml_dispatch('realsqrt', ml.abs(x))
    pass_ = ml.ml_set(pass_, ml.true, 4)
    X = ml.ml_horzcat(x, x)
    try:
        ml.ml_dispatch('realsqrt', ml.ml_mtimes(1j, X))
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realsqrt:complexRes'), 5)
    try:
        ml.ml_dispatch('realsqrt', X)
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realsqrt:complexRes'), 6)
    ml.ml_dispatch('realsqrt', ml.ml_power(X, 2))
    pass_ = ml.ml_set(pass_, ml.true, 7)
    ml.ml_dispatch('realsqrt', ml.abs(X))
    pass_ = ml.ml_set(pass_, ml.true, 8)
    return pass_

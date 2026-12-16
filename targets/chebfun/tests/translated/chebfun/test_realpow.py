"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_realpow.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_realpow(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun('x', pref)
    try:
        ml.ml_dispatch('realpow', x, ml.ml_mrdivide(1, 3))
        pass_ = ml.ml_set(pass_, ml.false, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realpow:complexRes'), 1)
    try:
        ml.ml_dispatch('realpow', ml.ml_mtimes(1j, ml.abs(x)), 3)
        pass_ = ml.ml_set(pass_, ml.false, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realpow:complexRes'), 2)
    ml.ml_dispatch('realpow', x, 1)
    pass_ = ml.ml_set(pass_, ml.true, 3)
    ml.ml_dispatch('realpow', ml.ml_mtimes(1j, x), 0)
    pass_ = ml.ml_set(pass_, ml.true, 4)
    X = ml.ml_horzcat(x, x)
    try:
        ml.ml_dispatch('realpow', ml.ml_mtimes(1j, X), 3)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realpow:complexRes'), 5)
    try:
        ml.ml_dispatch('realpow', X, 0.42)
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:realpow:complexRes'), 6)
    ml.ml_dispatch('realpow', X, 1)
    pass_ = ml.ml_set(pass_, ml.true, 7)
    ml.ml_dispatch('realpow', ml.ml_mtimes(1j, X), 0)
    pass_ = ml.ml_set(pass_, ml.true, 8)
    return pass_

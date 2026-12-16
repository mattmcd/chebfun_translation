"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_vectorCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vectorCheck(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    warnState = ml.warning()
    ml.warning('off', 'CHEBFUN:CHEBFUN:vectorcheck:vectorize')
    ml.warning('off', 'CHEBFUN:CHEBFUN:vectorcheck:transpose')
    try:
        f = chebfun((lambda x: 1), pref)
        g = chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 1)
        f = chebfun((lambda x: ml.ml_transpose(ml.sin(x))), pref)
        g = chebfun(ml.sin, pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 2)
        f = chebfun((lambda x: ml.ml_transpose(ml.sin(x))))
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, chebfun(ml.sin))), 0), 2)
        f = chebfun((lambda x: ml.quadgk(ml.cos, x, 2)))
        g = chebfun((lambda x: ml.quadgk(ml.cos, x, 2)), 'vectorize')
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 3)
        f = chebfun((lambda x: ml.ml_horzcat(1, 2, 3)), pref)
        g = chebfun(ml.ml_horzcat(1, 2, 3), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 4)
        f = chebfun((lambda x: ml.ml_transpose(ml.ml_horzcat(x, x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        g = chebfun((lambda x: ml.ml_horzcat(x, x)), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 5)
        f = chebfun((lambda x: ml.ml_transpose(ml.ml_horzcat(x, x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
        g = chebfun((lambda x: ml.ml_horzcat(x, x)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 6)
        f = chebfun((lambda x: ml.ml_transpose(ml.ml_horzcat(x, x, x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        g = chebfun((lambda x: ml.ml_horzcat(x, x, x)), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 7)
        f = chebfun((lambda x: ml.ml_transpose(ml.ml_horzcat(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.exp(ml.ml_neg(ml.ml_power(x, 2)))))), ml.ml_horzcat(0, ml.inf), pref)
        g = chebfun((lambda x: ml.ml_horzcat(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), ml.ml_horzcat(0, ml.inf), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), 1e-10), 8)
        f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), 1)), pref)
        g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_add(1, ml.ml_mtimes(0, x)))), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 9)
        f = chebfun((lambda x: ml.ml_horzcat(1, 1)), pref)
        g = chebfun(ml.ml_horzcat(1, 1), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 10)
        f = chebfun((lambda x: ml.ml_mrdivide(x, ml.cos(x))), pref)
        g = chebfun((lambda x: ml.ml_rdivide(x, ml.cos(x))), pref)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g)), 0), 11)
        ml.warning(warnState)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.warning(warnState)
        ml.rethrow(ME)
    return pass_

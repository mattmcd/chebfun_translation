"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_nodots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_nodots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun('x')
    tol = 1e-14
    try:
        a = ml.ml_mtimes(x, x)
        b = chebfun((lambda x: ml.ml_mtimes(x, x)))
        c = chebfun('x*x')
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.norm(ml.ml_sub(a, b)), ml.norm(ml.ml_sub(a, c))), tol), 1)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 1)
    try:
        a = ml.ml_mrdivide(x, ml.ml_add(2, x))
        b = chebfun((lambda x: ml.ml_mrdivide(x, ml.ml_add(2, x))))
        c = chebfun('x/(2+x)')
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.norm(ml.ml_sub(a, b)), ml.norm(ml.ml_sub(a, c))), tol), 2)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 2)
    try:
        a = ml.ml_mpower(x, 2)
        b = chebfun((lambda x: ml.ml_mpower(x, 2)))
        c = chebfun('x^2')
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.norm(ml.ml_sub(a, b)), ml.norm(ml.ml_sub(a, c))), tol), 3)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 3)
    x = chebfun('x')
    x = ml.ml_horzcat(x, x)
    tol = 1e-14
    try:
        a = ml.ml_mtimes(x, x)
        b = ml.ml_times(x, x)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(a, b)), tol), 4)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 4)
    try:
        a = ml.ml_mrdivide(x, ml.ml_add(2, x))
        b = ml.ml_rdivide(x, ml.ml_add(2, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(a, b)), tol), 5)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 5)
    try:
        a = ml.ml_mpower(x, 2)
        b = ml.ml_power(x, 2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(a, b)), tol), 6)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 6)
    try:
        chebfun('x*x', 'vectorcheck', 'off')
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'MATLAB:innerdim'), 7)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_isnan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isnan(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    p = pref
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: x), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), n, 1)
        f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), n, 2)
        f = testclass.make(ml.NaN)
        pass_ = ml.ml_set(pass_, ml.isnan(f), n, 3)
        try:
            f = testclass.make((lambda x: ml.ml_add(x, ml.NaN)))
            pass_ = ml.ml_set(pass_, ml.isnan(f), n, 4)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), n, 4)
        try:
            g = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_add(x, ml.NaN))))
            pass_ = ml.ml_set(pass_, ml.isnan(g), n, 5)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), n, 5)
    return pass_

def myfun(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.ml_rdivide(1, x)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(x))
    ignored = _out_0
    n = _out_1
    y = ml.ml_set(y, ml.NaN, n)
    return y

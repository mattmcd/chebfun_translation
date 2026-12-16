"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_splitting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
splitting = LazySymbol('chebfun_target.translated.splitting', 'splitting')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_splitting(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    p = chebfunpref()
    chebfunpref.setDefaults('factory')
    warnState = ml.warning('off', 'CHEBFUN:splitting:deprecated')
    try:
        pass_ = ml.ml_set(pass_, ml.strcmp(splitting(), 'off'), 1)
        pass_ = ml.ml_set(pass_, ml.strcmp(splitting('on'), 'off'), 2)
        pass_ = ml.ml_set(pass_, ml.strcmp(splitting(), 'on'), 3)
        F = (lambda x: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sign(x)))
        f = chebfun((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_horzcat(ml.ml_neg(1), 1))
        x = ml.linspace(ml.ml_neg(1), 1, 20)
        err = ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_get(F, x)), ml.inf)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.numel(ml.ml_gt(ml.ml_getfield(f, 'domain'), 1))) and ml.ml_bool(ml.ml_lt(err, 1e-5))), 4)
        pass_ = ml.ml_set(pass_, ml.strcmp(splitting('off'), 'on'), 5)
        pass_ = ml.ml_set(pass_, ml.strcmp(splitting(), 'off'), 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        chebfunpref.setDefaults(p)
        ml.warning(warnState)
        ml.rethrow(ME)
    chebfunpref.setDefaults(p)
    ml.warning(warnState)
    return pass_

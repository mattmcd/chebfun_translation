"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_blowup.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
blowup = LazySymbol('chebfun_target.translated.blowup', 'blowup')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_blowup(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    p = chebfunpref()
    chebfunpref.setDefaults('factory')
    warnState = ml.warning('off', 'CHEBFUN:blowup:deprecated')
    try:
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup(), 0), 1)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup('on'), 0), 2)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup(), 1), 3)
        F = (lambda x: ml.ml_rdivide(1, ml.ml_add(x, 1)))
        f = chebfun((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_horzcat(ml.ml_neg(1), 1))
        x = ml.ml_mtimes(0.9, ml.linspace(ml.ml_neg(1), 1, 20))
        err = ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_get(F, x)), ml.inf)
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
        p2 = chebfunpref()
        pass_ = ml.ml_set(pass_, ml.all(ml.strcmp(ml.ml_getfield(ml.ml_getfield(p2, 'blowupPrefs'), 'defaultSingType'), 'pole')), 5)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup(2), 1), 6)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup(), 2), 7)
        F = (lambda x: ml.ml_rdivide(1, ml.sqrt(ml.ml_add(x, 1))))
        f = chebfun((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_horzcat(ml.ml_neg(1), 1))
        x = ml.ml_mtimes(0.9, ml.linspace(ml.ml_neg(1), 1, 20))
        err = ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_get(F, x)), ml.inf)
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 8)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup('off'), 2), 9)
        pass_ = ml.ml_set(pass_, ml.ml_eq(blowup(), 0), 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        chebfunpref.setDefaults(p)
        ml.warning(warnState)
        ml.rethrow(ME)
    chebfunpref.setDefaults(p)
    ml.warning(warnState)
    return pass_

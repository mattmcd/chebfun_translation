"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_circconv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_circconv(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    testclass = trigtech()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1)
    f = chebfun()
    g = chebfun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_dispatch('circconv', f, g))) and ml.ml_bool(ml.isempty(ml.ml_dispatch('circconv', g, f)))), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(10, x)), ml.sin(ml.ml_mtimes(6, x)))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'periodic')
    try:
        h = ml.ml_dispatch('circconv', f, f)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'No support for array-valued CHEBFUN objects.'), 2)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(20, x))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    g = chebfun((lambda x: ml.cos(ml.cos(x))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'periodic')
    try:
        h = ml.ml_dispatch('circconv', f, g)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'No support for Chebyshev-based CHEBFUN objects.'), 3)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(20, x))), ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.pi), 'periodic')
    g = chebfun((lambda x: ml.cos(ml.cos(x))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'periodic')
    try:
        h = ml.ml_dispatch('circconv', f, g)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'Domains of f and g must match.'), 4)
    return pass_

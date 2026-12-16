"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    data = chebtech.parseDataInputs(ml.struct())
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    f = (lambda x: ml.tanh(ml.sin(ml.ml_mtimes(ml.pi, x))))
    g = ml.ml_dispatch('populate', trigtech(), f, data, pref)
    x = trigtech.trigpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_getfield(g, 'values')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 1)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    f = (lambda x: ml.ml_horzcat(ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))), ml.sin(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.cos(ml.ml_mtimes(ml.pi, x))))
    g = ml.ml_dispatch('populate', trigtech(), f, data, pref)
    x = trigtech.trigpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_getfield(g, 'values')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 2)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    f = (lambda x: ml.tanh(ml.sin(ml.ml_mtimes(ml.pi, x))))
    g = ml.ml_dispatch('populate', trigtech(), f, data, pref)
    x = trigtech.trigpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_getfield(g, 'values')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 3)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    f = (lambda x: ml.ml_horzcat(ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))), ml.sin(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.cos(ml.ml_mtimes(ml.pi, x))))
    g = ml.ml_dispatch('populate', trigtech(), f, data, pref)
    x = trigtech.trigpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_getfield(g, 'values')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 4)
    try:
        f = (lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.NaN))
        ml.ml_dispatch('populate', trigtech(), f, data, pref)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Cannot handle functions that evaluate to Inf or NaN.'), 5)
    try:
        f = (lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.Inf))
        ml.ml_dispatch('populate', trigtech(), f, data, pref)
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Cannot handle functions that evaluate to Inf or NaN.'), 6)
    try:
        pref = ml.ml_setfield(pref, 'minSamples', 8)
        pref = ml.ml_setfield(pref, 'maxLength', 8)
        ml.ml_dispatch('populate', trigtech(), (lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), data, pref)
        pass_ = ml.ml_set(pass_, ml.true, 7)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 7)
    f = trigtech((lambda x: ml.ml_gt(x, ml.ml_neg(2))))
    g = trigtech(1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), ml.eps), 8)
    f = trigtech((lambda x: ml.ml_lt(x, ml.ml_neg(2))))
    g = trigtech(0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), ml.eps), 9)
    return pass_

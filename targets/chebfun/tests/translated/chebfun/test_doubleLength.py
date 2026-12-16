"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_doubleLength.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_doubleLength(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun(ml.sin, pref)
    g = chebfun(ml.sin, 'doubleLength', pref)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_sub(ml.ml_mtimes(2, ml.length(f)), 1), ml.length(g)), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.tanh(x))), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.tanh(x))), 'doubleLength', pref)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_sub(ml.ml_mtimes(2, ml.length(f)), 1), ml.length(g)), 2)
    f = chebfun(ml.ml_vertcat(3, 2, 1), 'doublelength')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 5), 3)
    f = chebfun(ml.ml_vertcat(3, 2, 1), 'coeffs', 'doublelength')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 5), 4)
    f = chebfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))))
    g = chebfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))), 'doublelength')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g), ml.ml_sub(ml.ml_mtimes(2, ml.length(f)), 1)), 5)
    pass_ = ml.ml_set(pass_, ml.false, 6)
    try:
        f = chebfun(ml.sign, 'doubleLength', 'splitting', 'on')
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.strcmpi(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:parseInputs:doubleLengthSplitting')):
            pass_ = ml.ml_set(pass_, ml.true, 6)
    pass_ = ml.ml_set(pass_, ml.false, 7)
    try:
        f = chebfun(ml.exp, ml.ml_horzcat(0, 0.2, 1), 'doubleLength')
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.strcmpi(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:parseInputs:doubleLengthBreakpoints')):
            pass_ = ml.ml_set(pass_, ml.true, 7)
    return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(42)
    r = ml.rand(2)
    A = chebmatrix(r)
    B = chebmatrix(ml.num2cell(r))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), 1e-14), 1)
    try:
        C = chebmatrix(ml.ml_cell((r,)))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBMATRIX:input:nonscalarcell'), 2)
    x = chebfun('x')
    f = ml.ml_horzcat(ml.sin(x), ml.cos(x))
    try:
        D = chebmatrix(ml.ml_cell((f,)))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBMATRIX:input:arraychebfun'), 3)
    E = chebmatrix(f)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(E, 'blocks')), 2), 4)
    return pass_

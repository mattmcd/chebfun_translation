"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = singfun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.real(f)), 1)
    f = singfun((lambda x: ml.ml_mtimes(1j, ml.sin(x))))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.real(f), 'singfun')), 2)
    f = singfun((lambda x: ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.isequal(ml.real(f), ml.ml_getfield(f, 'smoothPart')), 1)
    f = singfun((lambda x: ml.ml_rdivide(1, ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    pass_ = ml.ml_set(pass_, ml.isequal(ml.real(f), f), 2)
    f = ml.ml_mtimes(1j, f)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.real(f)), 3)
    f = singfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.sin(x), ml.ml_mtimes(1j, ml.cos(x))), ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    g = singfun((lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    h = ml.ml_sub(ml.real(f), g)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', h), 4)
    return pass_

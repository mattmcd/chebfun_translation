"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_imag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = singfun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.imag(f)), 1)
    f = singfun((lambda x: ml.sin(x)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.imag(f), 'singfun')), 2)
    f = singfun((lambda x: ml.ml_mtimes(1j, ml.exp(x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(ml.ml_mtimes(1j, ml.imag(f)), ml.ml_getfield(f, 'smoothPart'))), ml.ml_mtimes(10, ml.eps)), 3)
    f = singfun((lambda x: ml.ml_rdivide(1j, ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(ml.ml_mtimes(1j, ml.imag(f)), f)), ml.ml_mtimes(10, ml.eps)), 4)
    f = ml.ml_mtimes(1j, f)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.imag(f)), 5)
    f = singfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.sin(x), ml.ml_mtimes(1j, ml.cos(x))), ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    g = singfun((lambda x: ml.ml_rdivide(ml.cos(x), ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x)))))
    h = ml.ml_sub(ml.imag(f), g)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', h), 6)
    return pass_

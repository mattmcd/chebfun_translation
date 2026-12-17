"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = singfun((lambda x: ml.sqrt(ml.ml_sub(1, x))))
    c = ml.chebcoeffs(f, 10)
    exact = ml.ml_mtimes(ml.ml_vertcat(ml.sqrt(2), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(2), ml.sqrt(2)), 35)), ml.ml_mrdivide(2, ml.pi))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(c), 10), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ml_vertcat(1, 4)), exact)), ml.ml_mtimes(10, ml.eps)), 2)
    f = singfun((lambda x: ml.ml_times(ml.ml_add(ml.ml_add(1, ml.ml_power(x, 2)), ml.ml_power(x, 3)), ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))))), ml.struct('exponents', ml.ml_horzcat(0.5, 0.5)))
    c = ml.chebcoeffs(f, 10, 2)
    exact = ml.ml_mtimes(ml.ml_vertcat(ml.ml_mrdivide(8, 5), ml.ml_mrdivide(16, 315)), ml.ml_mrdivide(2, ml.pi))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(c), 10), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ml_vertcat(1, 4)), exact)), ml.ml_mtimes(10, ml.eps)), 4)
    return pass_

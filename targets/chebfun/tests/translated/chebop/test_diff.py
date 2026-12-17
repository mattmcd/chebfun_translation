"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(ml.ml_neg(3), ml.ml_neg(1.5))
    D = chebop((lambda u: ml.diff(u)), d)
    f = chebfun((lambda x: ml.exp(ml.ml_add(ml.ml_power(ml.sin(x), 2), 2))), d)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(D, f), ml.diff(f))), tol), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'linearize', D)
    L = _out_0
    res = _out_1
    isLinear = _out_2
    pass_ = ml.ml_set(pass_, ml.all(isLinear), 2)
    D2 = ml.ml_mtimes(ml.pi, chebop((lambda u: ml.diff(u, 2)), d))
    f = chebfun((lambda x: ml.exp(ml.ml_add(ml.ml_power(ml.sin(x), 2), 2))), d)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(D2, f), ml.ml_mtimes(ml.pi, ml.diff(f, 2)))), tol), 3)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'linearize', D)
    L = _out_0
    res = _out_1
    isLinear = _out_2
    pass_ = ml.ml_set(pass_, ml.all(isLinear), 4)
    return pass_

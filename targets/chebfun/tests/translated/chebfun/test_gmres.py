"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_gmres.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_gmres(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_getfield(pref, 'chebfuneps')
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d, pref)
    f = chebfun('exp(x)', d, pref)
    w = 100
    L = (lambda w=w: (lambda u: ml.ml_add(ml.diff(u), ml.ml_mtimes(ml.ml_mtimes(1j, w), u))))()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.gmres, L, f)
    u = _out_0
    flag = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_not(flag), 1)
    err = ml.abs(ml.ml_sub(ml.sum(ml.ml_times(f, ml.exp(ml.ml_times(ml.ml_times(1j, w), x)))), ml.ml_sub(ml.ml_times(ml.ml_get(u, 1), ml.exp(ml.ml_times(1j, w))), ml.ml_times(ml.ml_get(u, ml.ml_neg(1)), ml.exp(ml.ml_times(ml.ml_neg(1j), w))))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(100, tol)), 2)
    return pass_

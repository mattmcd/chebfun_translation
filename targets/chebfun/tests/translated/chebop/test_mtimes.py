"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun((lambda x: x), ml.ml_horzcat(0, ml.pi), pref)
    u = ml.sin(x)
    a = ml.sqrt(2)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.cos(u))))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(a, N), u), ml.ml_mtimes(a, ml.ml_mtimes(N, u)))), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(N, a), u), ml.ml_mtimes(a, ml.ml_mtimes(N, u)))), 2)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), ml.cos(v)), ml.ml_sub(ml.diff(v, 2), ml.sin(u)))))
    x = chebfun((lambda x: x), ml.ml_horzcat(0, ml.pi), pref)
    u = ml.sin(x)
    v = ml.exp(x)
    uv = ml.ml_vertcat(u, v)
    a = ml.sqrt(2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(a, N), uv), ml.ml_mtimes(a, ml.ml_mtimes(N, uv)))), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(N, a), uv), ml.ml_mtimes(a, ml.ml_mtimes(N, uv)))), 4)
    try:
        aaN = ml.ml_mtimes(ml.ml_horzcat(a, a), N)
        err = ml.ml_set(err, ml.inf, 5)
    except Exception:
        err = ml.ml_set(err, 0, 5)
    try:
        NN = ml.ml_mtimes(N, N)
        err = ml.ml_set(err, ml.inf, 6)
    except Exception:
        err = ml.ml_set(err, 0, 6)
    try:
        uN = ml.ml_mtimes(u, N)
        err = ml.ml_set(err, ml.inf, 7)
    except Exception:
        err = ml.ml_set(err, 0, 7)
    tol = 1e-14
    pass_ = ml.ml_lt(err, tol)
    return pass_

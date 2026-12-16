"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_deltaOps.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deltaOps(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    n = 6
    x = chebfun('x', ml.ml_horzcat(0, n))
    f = ml.ml_mtimes(0.5, ml.sin(x))
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
        f = ml.ml_add(f, ml.ml_mtimes(ml.randn(), ml.ml_dispatch('dirac', ml.ml_sub(x, j))))
    err = ml.norm(ml.ml_sub(ml.diff(ml.cumsum(f)), f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    x = chebfun('x')
    f = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_dispatch('dirac', ml.ml_sub(x, 0.5)), ml.ml_dispatch('dirac', x)), ml.ml_dispatch('dirac', ml.ml_add(x, 0.5))), ml.ml_dispatch('heaviside', x))
    err = ml.norm(ml.ml_sub(ml.diff(ml.cumsum(f)), f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    x = chebfun('x')
    f = ml.ml_add(ml.sign(x), ml.sign(ml.ml_sub(x, 0.5)))
    f2 = ml.ml_add(ml.ml_get(f, ml.ml_neg(1)), ml.cumsum(ml.diff(f)))
    err = ml.norm(ml.ml_sub(f, f2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    savedPrefs = chebfunpref()
    chebfunpref.setDefaults('enableDeltaFunctions', ml.true)
    try:
        x = chebfun('x', ml.ml_horzcat(0, 5))
        f = ml.ml_mtimes(0.5, ml.sin(x))
        A = ml.randn(4, 1)
        for j in ml.ml_iter(ml.ml_colon(1, 4)):
            f = ml.ml_add(f, ml.ml_mtimes(ml.ml_get(A, j), ml.ml_dispatch('dirac', ml.ml_sub(x, j))))
        F = ml.cumsum(ml.ml_mtimes(0.5, ml.sin(x)))
        for j in ml.ml_iter(ml.ml_colon(1, 4)):
            F = ml.ml_add(F, ml.ml_mtimes(ml.ml_get(A, j), ml.ml_dispatch('heaviside', ml.ml_sub(x, j))))
        err = ml.norm(ml.ml_sub(ml.diff(F), ml.ml_sub(f, ml.ml_get(f, 0))))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        chebfunpref.setDefaults(savedPrefs)
        ml.rethrow(ME)
    chebfunpref.setDefaults(savedPrefs)
    x = chebfun('x')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('innerProduct', ml.ml_dispatch('dirac', x), x), ml.eps), 5)
    x = chebfun('x')
    A = ml.ml_empty()
    A = ml.ml_horzcat(A, ml.ml_dispatch('dirac', ml.ml_sub(x, 1)))
    A = ml.ml_horzcat(A, ml.ml_dispatch('dirac', ml.ml_sub(x, 0.5)))
    A = ml.ml_horzcat(A, ml.ml_dispatch('dirac', ml.ml_sub(x, 0.0)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(A, ml.ML_COLON, 2), ml.ml_dispatch('dirac', ml.ml_sub(x, 0.5)))), ml.eps)) and ml.ml_bool(ml.ml_eq(ml.size(A, 2), 3))), 6)
    return pass_

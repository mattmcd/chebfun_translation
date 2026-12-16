"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_simplify(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    tol = ml.ml_getfield(pref, 'chebfuneps')
    op = (lambda x: ml.ml_horzcat(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(10, ml.ml_power(ml.ml_sub(x, 0.1), 2)))), ml.ml_rdivide(1e-7, ml.ml_add(1, ml.ml_mtimes(30, ml.ml_power(ml.ml_sub(x, 0.1), 2))))))
    f = chebfun((lambda op=op: (lambda x: ml.ml_get(op, x)))(), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    f2 = ml.ml_dispatch('simplify', f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_get(f2, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, tol), ml.norm(ml.ml_get(f, x), ml.inf))), 1)
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(pref, 'chebfuneps'))
    f2 = ml.ml_dispatch('simplify', f, tol)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), ml.ml_get(f2, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, tol), ml.norm(ml.ml_get(f, x), ml.inf))), 2)
    tol = ml.ml_getfield(pref, 'chebfuneps')
    f2 = ml.ml_dispatch('simplify', f, tol, 'globaltol')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(f2), ml.ml_mtimes(0.7, ml.length(f))), 3)
    return pass_

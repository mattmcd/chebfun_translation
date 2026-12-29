"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    exact = ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(2, 3)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), exact)), tol), 1)
    exact = 1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'inf'), exact)), tol), 2)
    exact = ml.ml_mpower(ml.ml_mrdivide(8, 5), ml.ml_mrdivide(1, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 4), exact)), tol), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(1j, x)), '@(x,y,z)1i*x'))
    exact = ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(2, 3)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), exact)), tol), 4)
    exact = 1
    thistol = tol
    if ml.ml_bool(ml.isempty(ml.ver('optim'))):
        thistol = 0.004
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'inf'), exact)), thistol), 5)
    exact = ml.ml_mpower(ml.ml_mrdivide(8, 5), ml.ml_mrdivide(1, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 4), exact)), tol), 6)
    return pass_

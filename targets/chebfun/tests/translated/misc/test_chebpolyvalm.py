"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_chebpolyvalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpolyvalm = LazySymbol('chebfun_target.translated.chebpolyvalm', 'chebpolyvalm')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpolyvalm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(0)
    p_cheb = ml.ml_add(ml.rand(3, 1), ml.ml_mtimes(ml.rand(3, 1), 1j))
    A = ml.ml_add(ml.rand(3), ml.ml_mtimes(ml.rand(3), 1j))
    f = chebtech2(ml.ml_cell((ml.ml_empty(), p_cheb)))
    p_poly = ml.ml_dispatch('poly', f)
    err = ml.norm(ml.ml_sub(polyvalm(p_poly, A), chebpolyvalm(ml.flipud(p_cheb), A)))
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    err = ml.norm(ml.ml_sub(polyvalm(ml.ml_transpose(p_poly), A), chebpolyvalm(ml.ml_transpose(ml.flipud(p_cheb)), A)))
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    try:
        chebpolyvalm(p_cheb, ml.rand(3, 4))
        pass_ = ml.ml_set(pass_, ml.false, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:chebpolyvalm:square'), 3)
    try:
        chebpolyvalm(ml.rand(2, 3), A)
        pass_ = ml.ml_set(pass_, ml.false, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:chebpolyvalm:vector'), 4)
    return pass_

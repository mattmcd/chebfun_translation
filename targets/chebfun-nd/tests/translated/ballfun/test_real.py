"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ml.real(ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(x, ml.ml_mtimes(1j, y))), '@(x,y,z)x+1i*y')))
        exact = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 1)
        f = ml.real(ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(z), ml.ml_mtimes(1j, ml.cos(y)))), '@(x,y,z)sin(z)+1i*cos(y)')))
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(z)), '@(x,y,z)sin(z)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

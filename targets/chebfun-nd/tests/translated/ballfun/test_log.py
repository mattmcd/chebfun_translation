"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_log.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_log(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ml.log(ballfun(ml.ml_anon((lambda r, lam, th: 10), '@(r,lam,th)10'), 'spherical'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.log(10)), '@(r,lam,th)log(10)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 1)
        f = ml.log(ballfun(ml.ml_anon((lambda x, y, z: ml.exp(y)), '@(x,y,z)exp(y)')))
        exact = ballfun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 2)
        f = ml.log(ballfun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(x, z))), '@(x,y,z)exp(x.*z)')))
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, z)), '@(x,y,z)x.*z'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

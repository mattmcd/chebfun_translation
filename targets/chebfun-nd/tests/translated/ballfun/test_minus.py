"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minus(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(x, y), ml.ml_power(x, 2))), '@(x,y,z)x+y+x.^2'))
        g = ml.ml_mtimes(2, f)
        h = ml.ml_sub(g, f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, f)), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        g = ml.ml_sub(f, 5)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_sub(ml.ml_times(r, ml.cos(th)), 5)), '@(r,lam,th)r.*cos(th)-5'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

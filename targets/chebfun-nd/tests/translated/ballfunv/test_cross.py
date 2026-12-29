"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cross(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        zero = ballfun(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'))
        F = ballfunv(f, zero, zero)
        G = ballfunv(zero, f, zero)
        H = ml.cross(F, G)
        Hexact = ballfunv(zero, zero, f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 1)
        F = ballfunv(f, zero, zero)
        G = ballfunv(f, zero, zero)
        H = ml.cross(F, G)
        Hexact = ballfunv(zero, zero, zero)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 2)
        F = ballfunv(zero, zero, f)
        G = ballfunv(zero, f, zero)
        H = ml.cross(F, G)
        Hexact = ballfunv(ml.ml_neg(f), zero, zero)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, y)), '@(x,y,z)x.*y'))
        Z = ballfun(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'))
        F = ballfunv(f, Z, Z)
        G = ballfunv(Z, f, Z)
        H = ml.ml_times(F, G)
        Hexact = ballfunv(Z, Z, Z)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 1)
        F = ballfunv(f, Z, Z)
        G = ballfunv(ml.ml_neg(f), Z, Z)
        H = ml.ml_times(F, G)
        Hexact = ballfunv(ml.ml_neg(ml.ml_power(f, 2)), Z, Z)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 2)
        F = ballfunv(f, ml.ml_mtimes(2, f), ml.ml_mtimes(3, f))
        G = ballfunv(ml.ml_mtimes(ml.ml_neg(2), f), f, ml.ml_neg(f))
        H = ml.ml_times(F, G)
        Hexact = ballfunv(ml.ml_mtimes(ml.ml_neg(2), ml.ml_power(f, 2)), ml.ml_mtimes(2, ml.ml_power(f, 2)), ml.ml_mtimes(ml.ml_neg(3), ml.ml_power(f, 2)))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, Hexact)), tol), 3)
        V = ballfunv(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(y)), '@(x,y,z)cos(y)'))
        exact = ballfunv(ml.ml_anon((lambda x, y, z: ml.ml_times(x, ml.cos(y))), '@(x,y,z)x.*cos(y)'), ml.ml_anon((lambda x, y, z: ml.ml_times(y, ml.cos(y))), '@(x,y,z)y.*cos(y)'), ml.ml_anon((lambda x, y, z: ml.ml_times(z, ml.cos(y))), '@(x,y,z)z.*cos(y)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(V, f), exact)), tol), 3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(f, V), exact)), tol), 4)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

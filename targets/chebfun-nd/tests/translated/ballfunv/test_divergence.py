"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_divergence(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        Vx = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)'), 'spherical')
        Vy = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.sin(lam))), '@(r,lam,th)r.*sin(th).*sin(lam)'), 'spherical')
        Vz = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        V = ballfunv(Vx, Vy, Vz)
        f = ml.ml_dispatch('divergence', V)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 3), '@(r,lam,th)3'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 1)
        v = ballfunv(ml.ml_anon((lambda x, y, z: ml.sin(x)), '@(x,y,z)sin(x)'), ml.ml_anon((lambda x, y, z: ml.ml_times(x, z)), '@(x,y,z)x.*z'), ml.ml_anon((lambda x, y, z: ml.cos(z)), '@(x,y,z)cos(z)'))
        lhs = ml.ml_dispatch('sum3', ml.ml_dispatch('div', v))
        rhs = ml.ml_dispatch('sum2', ml.dot(ml.ml_get(v, 1, ml.ML_COLON, ml.ML_COLON, 'spherical'), ml.ml_getfield(spherefunv, 'unormal')))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(lhs, rhs)), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

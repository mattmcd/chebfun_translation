"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        g = ml.sum(f, 1)
        exact = spherefun(ml.ml_anon((lambda lam, th: ml.ml_mrdivide(ml.ml_times(ml.cos(lam), ml.sin(th)), 4)), '@(lam,th)cos(lam).*sin(th)/4'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        g = ml.sum(f, 1)
        exact = spherefun(ml.ml_anon((lambda lam, th: ml.ml_mrdivide(1, 3)), '@(lam,th)1/3'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_power(ml.ml_times(ml.ml_times(r, ml.sin(lam)), ml.sin(th)), 2)), '@(r,lam,th)(r.*sin(lam).*sin(th)).^2'), 'spherical')
        g = ml.sum(f, 2)
        exact = diskfun(ml.ml_anon((lambda th, r: ml.ml_times(ml.ml_mtimes(ml.pi, ml.ml_power(r, 2)), ml.ml_power(ml.sin(th), 2))), '@(th,r)pi*r.^2.*sin(th).^2'), 'polar')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 3)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        g = ml.sum(f, 3)
        exact = diskfun(ml.ml_anon((lambda lam, r: ml.ml_mrdivide(ml.ml_mtimes(ml.ml_times(r, ml.cos(lam)), ml.pi), 2)), '@(lam,r)r.*cos(lam)*pi/2'), 'polar')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 4)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_poisson(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e7, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'))
        exact = ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(lam)), ml.sin(th))), '@(r,lam,th)r.*sin(lam).*sin(th)')
        bc = (lambda exact=exact: ml.ml_anon((lambda lam, th: ml.ml_get(exact, 1, th, lam)), '@(lam,th)exact(1,th,lam)'))()
        u = ml.ml_dispatch('poisson', f, bc, 39, 40, 41)
        exact = ballfun(exact, 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 1)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2))), '@(r,lam,th)r.^2.*sin(th).^2'), 'spherical')
        f = ml.ml_dispatch('laplacian', exact)
        bc = ml.ml_anon((lambda lam, th: ml.ml_mtimes(2, ml.ml_power(ml.sin(th), 2))), '@(lam,th)2*sin(th).^2')
        u = ml.ml_dispatch('poisson', f, bc, 39, 40, 41, 'neumann')
        pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 1), ml.diff(exact, 1))), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 2), ml.diff(exact, 2))), tol)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 3), ml.diff(exact, 3))), tol))), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

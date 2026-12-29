"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)'), 'spherical')
        g = ml.diff(f, 1)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(lam), 2))), '@(r,lam,th)r.^2.*sin(th).^2.*cos(lam).^2'), 'spherical')
        g = ml.diff(f, 1)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(2, r), ml.sin(th)), ml.cos(lam))), '@(r,lam,th)2*r.*sin(th).*cos(lam)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.sin(lam))), '@(r,lam,th)r.*sin(th).*sin(lam)'), 'spherical')
        g = ml.diff(f, 2)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 3)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.sin(lam), 2))), '@(r,lam,th)r.^2.*sin(th).^2.*sin(lam).^2'), 'spherical')
        g = ml.diff(f, 2)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(2, r), ml.sin(th)), ml.sin(lam))), '@(r,lam,th)2*r.*sin(th).*sin(lam)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 4)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.sin(lam), 2))), '@(r,lam,th)r.^2.*sin(th).^2.*sin(lam).^2'), 'spherical')
        g = ml.diff(f, 2, 2)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 2), '@(r,lam,th)2'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 5)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        g = ml.diff(f, 3)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 6)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(th), 2))), '@(r,lam,th)r.^2.*cos(th).^2'), 'spherical')
        g = ml.diff(f, 3, 2)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 2), '@(r,lam,th)2'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 7)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)x.^2+y.^2+z.^2'))
        g = ml.diff(f, 1, 1)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, x)), '@(x,y,z)2*x'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 8)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

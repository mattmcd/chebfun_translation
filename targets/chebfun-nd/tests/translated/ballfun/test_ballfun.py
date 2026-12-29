"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_ballfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ballfun(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        F = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps')
        f = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.sin(lam))), '@(r,lam,th)r.*sin(th).*sin(lam)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 3)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, z)), '@(x,y,z)x.*z'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam)), r), ml.cos(th))), '@(r,lam,th)r.*sin(th).*cos(lam).*r.*cos(th)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 4)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.sin(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam)), r), ml.sin(th)), ml.sin(lam)), r), ml.cos(th)))), '@(r,lam,th)sin(r.*sin(th).*cos(lam).*r.*sin(th).*sin(lam).*r.*cos(th))'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 5)
        m = 10
        n = 11
        p = 12
        F = ml.zeros(m, n, p)
        F = ml.ml_set_cow(F, ml.ml_mrdivide(1, 2), 2, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.floor(ml.ml_mrdivide(p, 2)))
        F = ml.ml_set_cow(F, ml.ml_mrdivide(1, 2), 2, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 2))
        f = ballfun(F, 'coeffs')
        g = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 6)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
        g = ballfun(ml.ml_anon((lambda r, lam, th: ml.cos(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam)), r), ml.sin(th)), ml.sin(lam)), r), ml.cos(th)))), '@(r,lam,th)cos(r.*sin(th).*cos(lam).*r.*sin(th).*sin(lam).*r.*cos(th))'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 7)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
        g = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), 'vectorize')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 8)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, z)), '@(x,y,z)x.*z'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam)), r), ml.cos(th))), '@(r,lam,th)r.*sin(th).*cos(lam).*r.*cos(th)'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 9)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.sin(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam)), r), ml.sin(th)), ml.sin(lam)), r), ml.cos(th)))), '@(r,lam,th)sin(r.*sin(th).*cos(lam).*r.*sin(th).*sin(lam).*r.*cos(th))'), 'spherical')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 10)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(x, y)), '@(x,y,z)x*y'), 'vectorize')
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, y)), '@(x,y,z)x.*y'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 11)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, z), y)), '@(x,y,z)x*z*y'), 'vectorize')
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, z), y)), '@(x,y,z)x.*z.*y'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 12)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'), ml.ml_horzcat(50, 51, 52))
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 13)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        f = ballfun(exact, ml.ml_horzcat(51, 50, 49), 'vectorize')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 14)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(x, y))), '@(x,y,z)sin(x.*y)'))
        E = ml.ml_dispatch('coeffs3', exact, 49, 50, 51)
        f = ballfun(E, 'coeffs', ml.ml_horzcat(51, 53, 51))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 15)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

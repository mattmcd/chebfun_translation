"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        exact = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        F = ml.feval(f, ml.ml_horzcat(0.5, 0.7), ml.ml_horzcat(0, 0), ml.ml_horzcat(ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.pi, 2)), 'spherical')
        exact = ml.ml_horzcat(0.5, 0.7)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON))), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        F = ml.feval(f, ml.ml_horzcat(1, 1), ml.ml_horzcat(ml.ml_mrdivide(ml.pi, 4), ml.ml_mrdivide(ml.pi, 3)), ml.ml_horzcat(ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.pi, 2)), 'spherical')
        exact = ml.ml_vertcat(ml.cos(ml.ml_mrdivide(ml.pi, 4)), ml.cos(ml.ml_mrdivide(ml.pi, 3)))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON))), tol), 2)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        F = ml.feval(f, ml.ml_horzcat(1, 1), ml.ml_horzcat(0, 0), ml.ml_horzcat(ml.ml_mrdivide(ml.pi, 5), ml.ml_mrdivide(ml.pi, 7)), 'spherical')
        exact = ml.zeros(1, 1, 2)
        exact = ml.ml_set_cow(exact, ml.sin(ml.ml_mrdivide(ml.pi, 5)), 1, 1, 1)
        exact = ml.ml_set_cow(exact, ml.sin(ml.ml_mrdivide(ml.pi, 7)), 1, 1, 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON))), tol), 3)
        S = ml.ml_horzcat(22, 23, 25)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, y)), '@(x,y,z)x.*y'))
        r = chebpts(ml.ml_get(S, 1))
        lam = ml.ml_mtimes(ml.pi, trigpts(ml.ml_get(S, 2)))
        th = ml.ml_mtimes(ml.pi, trigpts(ml.ml_get(S, 3)))
        exact = ballfun.coeffs2vals(ml.ml_dispatch('coeffs3', f, ml.ml_get(S, 1), ml.ml_get(S, 2), ml.ml_get(S, 3)))
        F = ml.ml_dispatch('fevalm', f, r, lam, th)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON))), tol), 4)
        f = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        F = ml.ml_get(f, 1, 0, 0)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(1, F)), tol), 5)
        f = ballfun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
        F = ml.ml_get(f, 0, 0.5, 0)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(0.5, F)), tol), 6)
        f = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        F = ml.ml_get(f, 0, 0, ml.ml_neg(0.3))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_neg(0.3), F)), tol), 7)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        g = ml.ml_get(f, 1, ml.ML_COLON, ml.ML_COLON, 'spherical')
        h = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.cos(lam), ml.sin(th))), '@(lam,th)cos(lam).*sin(th)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 8)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)'), 'spherical')
        g = ml.ml_get(f, 0.5, ml.ML_COLON, ml.ML_COLON, 'spherical')
        h = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(0.5, ml.cos(th))), '@(lam,th)0.5.*cos(th)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 9)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.cos(x), 1j)), '@(x,y,z)cos(x)*1i'))
        pass_ = ml.ml_set_cow(pass_, ml.abs(ml.ml_sub(ml.ml_get(f, 0, 0, 0), 1j)), 10)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ones(21, 20, 22))
        V1 = ballfun.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        g = ml.ml_add(f, f)
        V2 = ballfun.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V2, ml.ML_COLON), ml.ml_mtimes(2, ml.ml_get(V1, ml.ML_COLON))), ml.inf), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_times(ml.ml_power(x, 2), ml.cos(y)), 1)), '@(x,y,z)x.^2.*cos(y)-1'))
        g = ml.ml_add(f, 1)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_power(x, 2), ml.cos(y))), '@(x,y,z)x.^2.*cos(y)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(y, ml.sin(z))), '@(x,y,z)y.*sin(z)'))
        g = ml.ml_add(3, f)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(y, ml.sin(z)), 3)), '@(x,y,z)y.*sin(z)+3'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 3)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, ml.ml_power(ml.sin(z), 2)), ml.cos(y))), '@(x,y,z)x.*sin(z).^2.*cos(y)'))
        g = ml.ml_add(ml.ml_add(3, f), 2)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(x, ml.ml_power(ml.sin(z), 2)), ml.cos(y)), 5)), '@(x,y,z)x.*sin(z).^2.*cos(y)+5'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 4)
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'))
        g = ml.ml_add(f, f)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: 2), '@(r,lam,th)2'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 5)
        f = ml.ml_add(ballfun(0), 1)
        exact = ballfun(1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 6)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

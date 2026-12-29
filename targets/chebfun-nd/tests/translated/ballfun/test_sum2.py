"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum2(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        ff = ml.ml_dispatch('sum2', f, ml.ml_horzcat(2, 3))
        g = chebfun(ml.ml_anon((lambda r: ml.ml_mtimes(4, ml.pi)), '@(r)4*pi'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ff, g)), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
        ff = ml.ml_dispatch('sum2', f, ml.ml_horzcat(3, 2))
        g = chebfun(ml.ml_anon((lambda r: 0), '@(r)0'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ff, g)), tol), 2)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)'), 'spherical')
        ff = ml.ml_dispatch('sum2', f, ml.ml_horzcat(1, 3))
        g = chebfun(ml.ml_anon((lambda lam: ml.ml_mrdivide(ml.ml_mtimes(ml.cos(lam), ml.pi), 8)), '@(lam)cos(lam)*pi/8'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ff, g)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

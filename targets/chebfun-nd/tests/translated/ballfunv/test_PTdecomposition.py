"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_PTdecomposition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_PTdecomposition(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        p = ballfun(ml.ml_anon((lambda r, lam, th: ml.cos(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.cos(lam)), ml.sin(lam)))), '@(r,lam,th)cos(r.^2.*sin(th).^2.*cos(lam).*sin(lam))'), 'spherical')
        t = ballfun(ml.ml_anon((lambda r, lam, th: ml.sin(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.sin(th)), ml.cos(th)), ml.sin(lam)))), '@(r,lam,th)sin(r.^2.*sin(th).*cos(th).*sin(lam))'), 'spherical')
        V = ballfunv.PT2ballfunv(p, t)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'PTdecomposition', V)
        p2 = _out_0
        t2 = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(p, 2, 'spherical'), ml.diff(p2, 2, 'spherical'))), tol), 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(p, 3, 'spherical'), ml.diff(p2, 3, 'spherical'))), tol), 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(t, 2, 'spherical'), ml.diff(t2, 2, 'spherical'))), tol), 3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(t, 3, 'spherical'), ml.diff(t2, 3, 'spherical'))), tol), 4)
        p = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_times(y, z))), '@(x,y,z)x.^2+y.*z'))
        t = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
        V = ballfunv.PT2ballfunv(p, t)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'PTdecomposition', V)
        p2 = _out_0
        t2 = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(p, 2, 'spherical'), ml.diff(p2, 2, 'spherical'))), tol), 5)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(p, 3, 'spherical'), ml.diff(p2, 3, 'spherical'))), tol), 6)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(t, 2, 'spherical'), ml.diff(t2, 2, 'spherical'))), tol), 7)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(t, 3, 'spherical'), ml.diff(t2, 3, 'spherical'))), tol), 8)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

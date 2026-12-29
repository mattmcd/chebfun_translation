"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        vals_exact = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        zero = ballfun(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'))
        r = 0.5
        lam = ml.pi
        th = ml.ml_mrdivide(ml.pi, 2)
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'), 'spherical')
        F = ballfunv(f, zero, zero)
        vals = ml.feval(F, r, lam, th, 'spherical')
        vals_exact = ml.zeros(1, 1, 1, 3)
        vals_exact = ml.ml_set_cow(vals_exact, 1, ml.ML_COLON, ml.ML_COLON, ml.ML_COLON, 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(vals, ml.ML_COLON), ml.ml_get(vals_exact, ml.ML_COLON)), ml.inf), tol), 1)
        f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)'), 'spherical')
        F = ballfunv(zero, zero, f)
        vals = ml.feval(F, r, lam, th, 'spherical')
        vals_exact = ml.zeros(1, 1, 1, 3)
        vals_exact = ml.ml_set_cow(vals_exact, ml.ml_neg(0.5), ml.ML_COLON, ml.ML_COLON, ml.ML_COLON, 3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(vals, ml.ML_COLON), ml.ml_get(vals_exact, ml.ML_COLON)), ml.inf), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vals2coeffs(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        V2 = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        X = ml.ones(21, 22, 23)
        V = ballfun.vals2coeffs(X)
        V2 = ml.zeros(21, 22, 23)
        V2 = ml.ml_set_cow(V2, 1, 1, 12, 12)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, ml.ML_COLON), ml.ml_get(V2, ml.ML_COLON))), tol), 1)
        S = ml.ml_horzcat(100, 150, 200)
        m = ml.ml_get(S, 1)
        n = ml.ml_get(S, 2)
        p = ml.ml_get(S, 3)
        X = ml.ones(S)
        V = ballfun.vals2coeffs(X)
        V2 = ml.zeros(S)
        V2 = ml.ml_set_cow(V2, 1, 1, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, ml.ML_COLON), ml.ml_get(V2, ml.ML_COLON))), tol), 2)
        f = ml.ml_anon((lambda lam: ml.exp(ml.ml_mtimes(1j, lam))), '@(lam)exp(1i*lam)')
        lam = ml.ml_mtimes(ml.pi, trigpts(3))
        vals = ml.ml_transpose(ml.ml_get(f, lam))
        cfs = ml.ml_horzcat(0, 0, 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ballfun.vals2coeffs(vals), cfs)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.sin(x), y), z)), '@(x,y,z)sin(x).*y.*z'))
        exact = ml.ml_getfield(f, 'coeffs')
        cfs = ballfun.vals2coeffs(ballfun.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exact, ml.ML_COLON), ml.ml_get(cfs, ml.ML_COLON)), ml.inf), tol), 1)
        f = ml.ml_anon((lambda lam: ml.exp(ml.ml_mtimes(1j, lam))), '@(lam)exp(1i*lam)')
        lam = ml.ml_mtimes(ml.pi, trigpts(3))
        vals = ml.ml_transpose(ml.ml_get(f, lam))
        cfs = ml.ml_horzcat(0, 0, 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ballfun.coeffs2vals(cfs), vals)), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_

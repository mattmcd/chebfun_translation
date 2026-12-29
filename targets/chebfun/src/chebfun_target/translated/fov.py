"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/fov.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fov(A: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, pref) if _a is not _UNSET])
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        f = ml.ml_empty()
        lineSegs = ml.ml_empty()
        theta = ml.ml_empty()
        lVal = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            pref = chebfunpref()
        pref = ml.ml_setfield(pref, 'splitting', ml.true)
        pref = ml.ml_setfield(pref, 'domain', ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
        f = chebfun((lambda A=A: (lambda theta: fovCurve(theta, A)))(), pref)
        f = ml.ml_dispatch('merge', f)
        if ml.ml_bool(ml.ml_eq(_nargout, 1)):
            return ml.ml_return_n(_nargout, f, lineSegs, theta)
        ends = ml.ml_getfield(f, 'domain')
        delta = 1e-14
        if ml.ml_bool(ml.any(ml.ml_lt(ml.diff(ends), delta))):
            delta = ml.ml_mrdivide(ml.min(ml.diff(ends)), 3)
        m = ml.ml_sub(ml.length(ends), 1)
        lVal = ml.feval(f, ml.ml_get(ends, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ends, 0, 1), 1))), 'left')
        lVal = ml.ml_set_cow(lVal, ml.feval(f, ml.ml_get(ends, ml.ml_end(ends, 0, 1)), 'left'), 1)
        rVal = ml.feval(f, ml.ml_get(ends, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ends, 0, 1), 1))), 'right')
        tol = ml.ml_mtimes(ml.ml_mtimes(10, delta), ml.max(ml.abs(ml.ml_horzcat(lVal, rVal)), ml.ml_empty(), 2))
        discont = ml.ml_gt(ml.abs(ml.ml_sub(lVal, rVal)), tol)
        theta = ml.ml_get(ends, discont)
        lineSegs = chebfun(ml.ml_vertcat(ml.ml_get(lVal, discont), ml.ml_get(rVal, discont)), ml.ml_horzcat(ml.ml_neg(1), 1), 'tech', chebtech2)
        return ml.ml_return_n(_nargout, f, lineSegs, theta)

def fovCurve(theta: Any = _UNSET, A: Any = _UNSET) -> Any:
    z = ml.ml_empty()
    z = ml.ml_nan(ml.size(theta))
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(theta))):
        r = ml.exp(ml.ml_mtimes(1j, ml.ml_get(theta, j)))
        B = ml.ml_mtimes(r, A)
        H = ml.ml_mrdivide(ml.ml_add(B, ml.ml_ctranspose(B)), 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, H)
        X = _out_0
        D = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.diag(D))
        ignored = _out_0
        k = _out_1
        v = ml.ml_get(X, ml.ML_COLON, k)
        z = ml.ml_set_cow(z, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(v), A), v), ml.ml_mtimes(ml.ml_ctranspose(v), v)), j)
    return z

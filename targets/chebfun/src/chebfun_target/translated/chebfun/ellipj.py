"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ellipj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ellipj(u: Any = _UNSET, m: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (u, m, pref) if _a is not _UNSET])
        sn = ml.ml_empty()
        cn = ml.ml_empty()
        dn = ml.ml_empty()
        def fudge(x: Any = _UNSET, tol: Any = _UNSET) -> Any:
            if x is not _UNSET:
                x = ml.ml_copy(x)
            x = ml.ml_set(x, 0, ml.ml_and(ml.ml_lt(x, 0), ml.ml_gt(x, ml.ml_neg(tol))), ml.ML_COLON)
            x = ml.ml_set(x, 0, ml.ml_and(ml.ml_gt(x, 1), ml.ml_lt(x, ml.ml_add(1, tol))), ml.ML_COLON)
            return x

        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = chebfunpref()
            tol = ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps')
        elif ml.ml_bool(ml.ml_not(ml.isstruct(pref))):
            tol = pref
            pref = chebfunpref()
        else:
            tol = ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps')
        if ml.ml_bool(ml.isreal(u)):
            if ml.ml_bool(ml.isnumeric(m)):
                sn = ml.compose(u, (lambda m=m, tol=tol: (lambda u: ml.ml_dispatch('ellipj', u, m, tol)))(), pref)
                if ml.ml_bool(ml.ml_ge(_nargout, 2)):
                    cn = ml.compose(u, (lambda m=m, tol=tol: (lambda u: cnFun(u, m, tol)))(), pref)
                if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                    dn = ml.compose(u, (lambda m=m, tol=tol: (lambda u: dnFun(u, m, tol)))(), pref)
            elif ml.ml_bool(ml.isnumeric(u)):
                mTol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', m)), tol)
                sn = ml.compose(m, (lambda mTol=mTol, tol=tol, u=u: (lambda m: ml.ml_dispatch('ellipj', u, fudge(m, mTol), tol)))(), pref)
                if ml.ml_bool(ml.ml_ge(_nargout, 2)):
                    cn = ml.compose(m, (lambda mTol=mTol, tol=tol, u=u: (lambda m: cnFun(u, fudge(m, mTol), tol)))(), pref)
                if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                    dn = ml.compose(m, (lambda mTol=mTol, tol=tol, u=u: (lambda m: dnFun(u, fudge(m, mTol), tol)))(), pref)
            else:
                mTol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', m)), tol)
                sn = ml.compose(u, (lambda mTol=mTol, tol=tol: (lambda u, m: ml.ml_dispatch('ellipj', u, fudge(m, mTol), tol)))(), m, pref)
                if ml.ml_bool(ml.ml_ge(_nargout, 2)):
                    cn = ml.compose(u, (lambda mTol=mTol, tol=tol: (lambda u, m: cnFun(u, fudge(m, mTol), tol)))(), m, pref)
                if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                    dn = ml.compose(u, (lambda mTol=mTol, tol=tol: (lambda u, m: dnFun(u, fudge(m, mTol), tol)))(), m, pref)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', ml.real(u), m, tol)
            s = _out_0
            c = _out_1
            d = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', ml.imag(u), ml.ml_sub(1, m), tol)
            s1 = _out_0
            c1 = _out_1
            d1 = _out_2
            denom = ml.ml_rdivide(1, ml.ml_add(ml.ml_power(c1, 2), ml.ml_times(m, ml.ml_power(ml.ml_times(s, s1), 2))))
            sn = ml.ml_times(ml.ml_add(ml.ml_times(s, d1), ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(1j, c), d), s1), c1)), denom)
            if ml.ml_bool(ml.ml_ge(_nargout, 2)):
                cn = ml.ml_times(ml.ml_sub(ml.ml_times(c, c1), ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(1j, s), d), s1), d1)), denom)
            if ml.ml_bool(ml.ml_eq(_nargout, 3)):
                dn = ml.ml_times(ml.ml_sub(ml.ml_times(ml.ml_times(d, c1), d1), ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(1j, m), s), c), s1)), denom)
        return ml.ml_return_n(_nargout, sn, cn, dn)

def cnFun(u: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    cnOut = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', u, *(varargin[0] if varargin else ()))
    ignored = _out_0
    cnOut = _out_1
    ignored = _out_2
    return cnOut

def dnFun(u: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    dnOut = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', u, *(varargin[0] if varargin else ()))
    ignored = _out_0
    ignored = _out_1
    dnOut = _out_2
    return dnOut

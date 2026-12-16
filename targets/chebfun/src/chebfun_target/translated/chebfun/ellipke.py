"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ellipke.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ellipke(m: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (m, pref) if _a is not _UNSET])
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        k = ml.ml_empty()
        e = ml.ml_empty()
        def fudge(x: Any = _UNSET, tol: Any = _UNSET) -> Any:
            if x is not _UNSET:
                x = ml.ml_copy(x)
            x = ml.ml_set(x, 0, ml.ml_and(ml.ml_lt(x, 0), ml.ml_gt(x, ml.ml_neg(tol))), ml.ML_COLON)
            x = ml.ml_set(x, 0, ml.ml_and(ml.ml_gt(x, 1), ml.ml_lt(x, ml.ml_add(1, tol))), ml.ML_COLON)
            return x

        tol = ml.eps
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = chebfunpref()
            tol = ml.max(ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'), tol)
        elif ml.ml_bool(ml.isnumeric(pref)):
            tol = ml.max(pref, tol)
            pref = chebfunpref()
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'chebfuneps', tol)
            pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        else:
            tol = ml.max(ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'), tol)
        for j in ml.ml_iter(ml.ml_colon(ml.numel(m), 1, ml.ml_neg(1))):
            mTol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', ml.ml_get(m, j))), tol)
            try:
                k = ml.ml_set(k, ml.compose(ml.ml_get(m, j), (lambda mTol=mTol, tol=tol: (lambda m: ml.ml_dispatch('ellipke', fudge(m, mTol), ml.ml_mtimes(0.1, tol))))(), pref), j)
            except Exception as _raw_exc:
                ME = ml.ml_wrap_exception(_raw_exc)
                if ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'MATLAB:ellipke:MOutOfRange')):
                    ml.error('CHEBFUN:CHEBFUN:ellipke:MOutOfRange', 'M must be in the range 0 <= M <= 1.')
                else:
                    ml.rethrow(ME)
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            e = ml.ml_set(e, chebfun(), ml.numel(m))
            for j in ml.ml_iter(ml.ml_colon(ml.numel(m), 1, ml.ml_neg(1))):
                mTol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', ml.ml_get(m, j))), tol)
                e = ml.ml_set(e, ml.compose(ml.ml_get(m, j), (lambda mTol=mTol, tol=tol: (lambda m: eFun(fudge(m, mTol), tol)))(), pref), j)
        return ml.ml_return_n(_nargout, k, e)

def eFun(m: Any = _UNSET, tol: Any = _UNSET) -> Any:
    e = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ellipke', m, tol)
    ignored = _out_0
    e = _out_1
    return e

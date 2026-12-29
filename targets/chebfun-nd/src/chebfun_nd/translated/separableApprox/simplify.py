"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(f: Any = _UNSET, tol: Any = _UNSET, rank_flag: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol, rank_flag) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    simplifyRank = 0
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        tol = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        if ml.ml_bool(ml.strcmpi(tol, 'rank')):
            simplifyRank = 1
            pref = chebfunpref()
            tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.strcmpi(rank_flag, 'rank')))):
        simplifyRank = 1
    if ml.ml_bool(ml.ml_not(simplifyRank)):
        f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), tol, 'globaltol'))
        f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), tol, 'globaltol'))
        f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('resetPointValues', ml.ml_getfield(f, 'cols')))
        f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('resetPointValues', ml.ml_getfield(f, 'rows')))
    else:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, f)
        U = _out_0
        S = _out_1
        V = _out_2
        s = ml.diag(S)
        idx = ml.find(ml.ml_gt(s, tol), 1, 'last')
        f = ml.ml_setfield(f, 'cols', ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, idx)))
        f = ml.ml_setfield(f, 'pivotValues', ml.ml_rdivide(1, ml.ml_get(s, ml.ml_colon(1, idx))))
        f = ml.ml_setfield(f, 'rows', ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, idx)))
    return f

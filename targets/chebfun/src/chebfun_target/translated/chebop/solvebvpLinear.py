"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/solvebvpLinear.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solvebvpLinear(L: Any = _UNSET, rhs: Any = _UNSET, Ninit: Any = _UNSET, pref: Any = _UNSET, displayInfo: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, rhs, Ninit, pref, displayInfo) if _a is not _UNSET])
        if L is not _UNSET:
            L = ml.ml_copy(L)
        u = ml.ml_empty()
        info = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = cheboppref()
        L = ml.ml_setfield(L, 'constraint', ml.ml_neg(ml.ml_getfield(L, 'constraint')))
        del_ = ml.linsolve(L, rhs, pref)
        if ml.ml_bool(ml.ml_not(ml.isempty(Ninit))):
            u = ml.ml_add(Ninit, del_)
            u = ml.ml_dispatch('simplify', u)
        else:
            u = del_
        normRes = ml.norm(ml.ml_sub(ml.ml_mtimes(L, u), rhs), 'fro')
        if ml.ml_bool(ml.ml_gt(_nargin, 3)):
            ml.ml_get(displayInfo, 'linear', u, normRes, pref)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            info = ml.ml_setfield(info, 'error', normRes)
        return ml.ml_return_n(_nargout, u, info)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/tangentBVP.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tangentBVP(N: Any = _UNSET, u: Any = _UNSET, lambda_: Any = _UNSET, told: Any = _UNSET, tauold: Any = _UNSET, x: Any = _UNSET, dSum: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        t = ml.ml_empty()
        tau = ml.ml_empty()
        S = ml.ml_empty()
        Scon = ml.ml_empty()
        d = domain(u)
        S = ml.ml_dispatch('linearize', N, ml.ml_vertcat(u, lambda_), x)
        Jm = ml.ml_horzcat(ml.ml_mtimes(ml.ml_ctranspose(told), dSum), tauold)
        Scon = ml.ml_getfield(S, 'constraint')
        S = linop(ml.ml_vertcat(S, Jm))
        Scon = ml.ml_setfield(Scon, 'values', ml.ml_mtimes(0, ml.ml_getfield(Scon, 'values')))
        S = ml.ml_setfield(S, 'constraint', Scon)
        rhs = ml.ml_vertcat(chebfun(0, d), 1)
        ttau = ml.linsolve(S, rhs, prefs)
        t = ml.ml_cell_get(ttau, 1)
        tau = ml.ml_cell_get(ttau, 2)
        scale = ml.sqrt(ml.ml_add(ml.ml_mtimes(ml.ml_ctranspose(t), t), ml.ml_mpower(tau, 2)))
        t = ml.ml_mrdivide(t, scale)
        tau = ml.ml_mrdivide(tau, scale)
        return ml.ml_return_n(_nargout, t, tau)

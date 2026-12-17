"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/newtonBVP.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def newtonBVP(N: Any = _UNSET, u: Any = _UNSET, lam: Any = _UNSET, t: Any = _UNSET, tau: Any = _UNSET, x: Any = _UNSET, dsum: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        iter = ml.ml_empty()
        retract = ml.ml_empty()
        L = ml.ml_empty()
        Scon = ml.ml_empty()
        Jm = ml.ml_horzcat(ml.ml_mtimes(ml.ml_ctranspose(t), dsum), tau)
        normu = ml.norm(u)
        accept = 0
        iter = 0
        retract = 0
        while ml.ml_bool(ml.ml_not(accept)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'linearize', N, ml.ml_vertcat(u, lam), x)
            S = _out_0
            res = _out_1
            Scon = ml.ml_getfield(S, 'constraint')
            Scon = ml.ml_setfield(Scon, 'values', ml.ml_mtimes(0, ml.ml_getfield(Scon, 'values')))
            L = linop(ml.ml_vertcat(S, Jm))
            L = ml.ml_setfield(L, 'constraint', Scon)
            rhs = ml.ml_vertcat(ml.ml_neg(ml.ml_cell_get(res, 1)), 0)
            dudlam = ml.linsolve(L, rhs, prefs)
            du = ml.ml_cell_get(dudlam, 1)
            dlam = ml.ml_cell_get(dudlam, 2)
            u = ml.ml_add(u, du)
            lam = ml.ml_add(lam, dlam)
            iter = ml.ml_add(iter, 1)
            if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.norm(du, 2), normu), 1e-3)):
                accept = 1
            elif ml.ml_bool(ml.ml_ge(iter, 5)):
                retract = 1
                return ml.ml_return_n(_nargout, u, lam, iter, retract)
        return ml.ml_return_n(_nargout, u, lam, iter, retract)

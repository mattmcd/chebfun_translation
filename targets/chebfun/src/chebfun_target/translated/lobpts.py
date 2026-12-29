"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/lobpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
jacpts = LazySymbol('chebfun_target.translated.jacpts', 'jacpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lobpts(n: Any = _UNSET, alp: Any = _UNSET, bet: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, alp, bet) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            alp = 0
            bet = 0
        if ml.ml_bool(ml.ml_eq(n, 1)):
            ml.error('CHEBFUN:lobpts:notSupported', 'N = 1 is not supported.')
        elif ml.ml_bool(ml.ml_eq(n, 2)):
            x = ml.ml_vertcat(ml.ml_neg(1), 1)
            w = ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(1, alp), bet)), ml.ml_horzcat(ml.beta(ml.ml_add(bet, 1), ml.ml_add(alp, 2)), ml.beta(ml.ml_add(alp, 1), ml.ml_add(bet, 2))))
            v = ml.ml_vertcat(ml.ml_neg(1), 1)
            return ml.ml_return_n(_nargout, x, w, v)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacpts, ml.ml_sub(n, 2), ml.ml_add(alp, 1), ml.ml_add(bet, 1))
        xi = _out_0
        w = _out_1
        v = _out_2
        x = ml.ml_vertcat(ml.ml_neg(1), xi, 1)
        w = ml.ml_horzcat(ml.ml_neg(1), w, 1)
        w = ml.ml_rdivide(w, ml.ml_transpose(ml.ml_sub(1, ml.ml_power(x, 2))))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(alp, 0)) and ml.ml_bool(ml.ml_eq(bet, 0)))):
            w = ml.ml_set_cow(w, ml.ml_mrdivide(2, ml.ml_mtimes(n, ml.ml_sub(n, 1))), ml.ml_horzcat(1, n))
        else:
            w = ml.ml_set_cow(w, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(1, alp), bet)), ml.beta(ml.ml_add(bet, 1), ml.ml_add(alp, n))), ml.beta(ml.ml_add(bet, 2), ml.ml_sub(n, 2))), ml.ml_sub(n, 2)), 1)
            w = ml.ml_set_cow(w, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(1, alp), bet)), ml.beta(ml.ml_add(alp, 1), ml.ml_add(bet, n))), ml.beta(ml.ml_add(alp, 2), ml.ml_sub(n, 2))), ml.ml_sub(n, 2)), n)
        v = ml.ml_rdivide(v, ml.ml_sub(1, ml.ml_power(xi, 2)))
        v = ml.ml_mrdivide(v, ml.max(ml.abs(v)))
        rhs = ml.ml_neg(ml.ml_vertcat(ml.sum(v), ml.sum(ml.ml_times(v, xi))))
        vend = ml.ml_mldivide(ml.ml_vertcat(ml.ml_horzcat(1, 1), ml.ml_horzcat(ml.ml_neg(1), 1)), rhs)
        v = ml.ml_vertcat(ml.ml_get(vend, 1), v, ml.ml_get(vend, 2))
        return ml.ml_return_n(_nargout, x, w, v)

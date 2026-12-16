"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/jaccoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2jac = LazySymbol('chebfun_target.translated.cheb2jac', 'cheb2jac')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jaccoeffs(f: Any = _UNSET, n: Any = _UNSET, alp: Any = _UNSET, bet: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n, alp, bet) if _a is not _UNSET])
    c = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        bet = alp
        alp = n
        n = ml.length(f)
    c = cheb2jac(ml.ml_getfield(f, 'coeffs'), alp, bet)
    s = ml.size(c)
    if ml.ml_bool(ml.ml_gt(ml.ml_get(s, 1), n)):
        c = ml.ml_get(c, ml.ml_colon(1, n), ml.ML_COLON)
    else:
        c = ml.ml_vertcat(c, ml.zeros(ml.ml_sub(n, ml.ml_get(s, 1)), ml.ml_get(s, 2)))
    return c

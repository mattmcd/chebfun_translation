"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    diffOp = operatorBlock.diff(dom)
    V = chebpoly(ml.ml_colon(1, 6))
    A = linop(diffOp)
    AV = ml.ml_mtimes(A, V)
    B = linop(ml.ml_mtimes(2, diffOp))
    BV = ml.ml_mtimes(B, V)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(2, AV), BV)), 1)
    tol = 1e-14
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    return pass_

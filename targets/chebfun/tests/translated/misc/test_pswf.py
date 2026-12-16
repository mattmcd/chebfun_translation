"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_pswf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
pswf = LazySymbol('chebfun_target.translated.pswf', 'pswf')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_pswf(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    P = pswf(ml.ml_colon(0, 9), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(P), P), ml.diag(ml.ml_rdivide(2, ml.ml_colon(1, 19, 2))))), 1e-10), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.roots(ml.ml_get(P, ml.ML_COLON, ml.ml_end(P, 1, 2)))), 9), 2)
    P4pi05 = ml.ml_neg(0.335179227182412994123178747)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(pswf(4, ml.pi), 0.5), P4pi05)), 1e-10), 3)
    val = 1.053221995207094811
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(pswf(0, 1), 0), val)), 1e-10), 4)
    val = 0.079588252262137702
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(pswf(100, 1), 0), val)), 1e-10), 5)
    val = ml.ml_neg(0.005959162025821166)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(pswf(33, 33), 0.9), val)), 1e-10), 6)
    val = ml.ml_neg(0.000000509171971545)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(pswf(1, 20), ml.ml_neg(1)), val)), 1e-10), 7)
    f = pswf(ml.ml_colon(0, 20), 100)
    L = legpoly(ml.ml_colon(0, 20))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.sign(ml.ml_get(f, 0.001)), ml.sign(ml.ml_get(L, 0.001)))), 8)
    return pass_

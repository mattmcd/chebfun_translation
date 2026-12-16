"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_jacpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
jacpoly = LazySymbol('chebfun_target.translated.jacpoly', 'jacpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jacpoly(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 1e-14
    J = jacpoly(ml.ml_colon(0, 3), 0.1, ml.ml_neg(0.3))
    Jx = ml.ml_transpose(ml.feval(J, 0.1))
    v4 = ml.ml_vertcat(1.000000000000000, 0.290000000000000, ml.ml_neg(0.413700000000000), ml.ml_neg(0.254186000000000))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(Jx, v4), ml.inf), 1)
    J = jacpoly(ml.ml_colon(0, 3), 0.1, ml.ml_neg(0.3), ml.ml_horzcat(0, 3))
    Jx = ml.ml_transpose(ml.feval(J, 0.1))
    v4 = ml.ml_vertcat(1.000000000000000, ml.ml_neg(0.640000000000000), 0.442244444444444, ml.ml_neg(0.2715069629629630))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(Jx, v4), ml.inf), 2)
    pass_ = ml.ml_lt(err, tol)
    J = jacpoly(ml.ml_horzcat(0, 2, 3), ml.ml_neg(0.25), ml.ml_neg(0.25))
    C = ml.chebcoeffs(J)
    tru = ml.ml_vertcat(ml.ml_horzcat(1, 0.109375, 0), ml.ml_horzcat(0, 0, 0.150390625), ml.ml_horzcat(0, 0.546875, 0), ml.ml_horzcat(0, 0, 0.451171875))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(C), ml.size(tru)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(C, ml.ML_COLON), ml.ml_get(tru, ml.ML_COLON))), tol))), 3)
    return pass_

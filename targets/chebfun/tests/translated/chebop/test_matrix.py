"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_matrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_matrix(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    D = chebop((lambda u: ml.diff(u)))
    D13 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(2.488033871712585), 2.821367205045918, ml.ml_neg(0.511966128287415), 0.178632794954082), ml.ml_horzcat(0.166666666666667, ml.ml_neg(1.333333333333333), 1.333333333333333, ml.ml_neg(0.166666666666667)), ml.ml_horzcat(ml.ml_neg(0.178632794954082), 0.511966128287415, ml.ml_neg(2.821367205045918), 2.488033871712584))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D, 3), D13)), 1)
    D4old = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(3.166666666666667), 4.000000000000000, ml.ml_neg(1.333333333333333), 0.500000000000000), ml.ml_horzcat(ml.ml_neg(1.000000000000000), 0.333333333333333, 1.000000000000000, ml.ml_neg(0.333333333333333)), ml.ml_horzcat(0.333333333333333, ml.ml_neg(1.000000000000000), ml.ml_neg(0.333333333333333), 1.000000000000000), ml.ml_horzcat(ml.ml_neg(0.500000000000000), 1.333333333333333, ml.ml_neg(4.000000000000000), 3.166666666666667))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D, 4, 'oldschool'), D4old)), 2)
    D2 = chebop((lambda u: ml.diff(u, 2)))
    D22 = ml.ml_vertcat(ml.ml_horzcat(4.161760458079525, ml.ml_neg(6.990187582825714), 4.323520916159047, ml.ml_neg(1.495093791412856)), ml.ml_horzcat(ml.ml_neg(1.495093791412856), 4.323520916159048, ml.ml_neg(6.990187582825714), 4.161760458079524))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, 2), D22)), 3)
    D24old = ml.ml_vertcat(ml.ml_horzcat(5.333333333333335, ml.ml_neg(9.333333333333336), 6.666666666666668, ml.ml_neg(2.666666666666667)), ml.ml_horzcat(3.333333333333334, ml.ml_neg(5.333333333333334), 2.666666666666667, ml.ml_neg(0.666666666666667)), ml.ml_horzcat(ml.ml_neg(0.666666666666666), 2.666666666666667, ml.ml_neg(5.333333333333334), 3.333333333333334), ml.ml_horzcat(ml.ml_neg(2.666666666666667), 6.666666666666668, ml.ml_neg(9.333333333333336), 5.333333333333335))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, 4, 'oldschool'), D24old)), 4)
    D2 = chebop((lambda u: ml.diff(u, 2)), ml.ml_horzcat(ml.ml_neg(1), 1), 0)
    D2bc = ml.ml_vertcat(ml.ml_horzcat(1, 0, 0, 0), ml.ml_horzcat(0, 0, 0, 1), D22)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, 2), D2bc)), 5)
    D24oldbc = ml.ml_vertcat(ml.ml_horzcat(1, 0, 0, 0), ml.ml_get(D24old, ml.ml_colon(2, 3), ml.ML_COLON), ml.ml_horzcat(0, 0, 0, 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, 4, 'oldschool'), D24oldbc)), 6)
    D2 = chebop((lambda u: ml.diff(u, 2)), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    D22cont = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, 1, ml.ml_neg(1), 0, 0, 0), ml.ml_horzcat(ml.ml_neg(1), ml.ml_mrdivide(8, 3), ml.ml_neg(8), ml.ml_mrdivide(19, 3), ml.ml_mrdivide(19, 3), ml.ml_neg(8), ml.ml_mrdivide(8, 3), ml.ml_neg(1)), ml.ml_horzcat(ml.ml_mtimes(4, D22), ml.ml_mtimes(0, D22)), ml.ml_horzcat(ml.ml_mtimes(0, D22), ml.ml_mtimes(4, D22)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, ml.ml_horzcat(2, 2)), D22cont)), 7)
    D24oldcont = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, 1, ml.ml_neg(1), 0, 0, 0), ml.ml_horzcat(ml.ml_mtimes(4, ml.ml_get(D24old, ml.ml_colon(2, 4), ml.ML_COLON)), ml.zeros(3, 4)), ml.ml_horzcat(ml.zeros(3, 4), ml.ml_mtimes(4, ml.ml_get(D24old, ml.ml_colon(1, 3), ml.ML_COLON))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_mrdivide(8, 3), ml.ml_neg(8), ml.ml_mrdivide(19, 3), ml.ml_mrdivide(19, 3), ml.ml_neg(8), ml.ml_mrdivide(8, 3), ml.ml_neg(1)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', D2, ml.ml_horzcat(4, 4), 'oldschool'), D24oldcont)), 8)
    pass_ = ml.ml_lt(err, tol)
    return pass_

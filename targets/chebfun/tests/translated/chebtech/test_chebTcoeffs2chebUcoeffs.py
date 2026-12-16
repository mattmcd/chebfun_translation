"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_chebTcoeffs2chebUcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebTcoeffs2chebUcoeffs(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    cU_exact = ml.ml_empty()
    pass_ = ml.ml_set(pass_, ml.isempty(chebtech.chebTcoeffs2chebUcoeffs(ml.ml_empty())), 1)
    cT = ml.ml_vertcat(1.875, 1.75, 1.0, 0.25, 0.125)
    cU = chebtech.chebTcoeffs2chebUcoeffs(cT)
    cU_exact = ml.ml_vertcat(1.375, 0.75, 0.4375, 0.125, 0.0625)
    err = ml.norm(ml.ml_sub(cU, cU_exact), ml.Inf)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    cT = ml.eye(5, 5)
    cU = chebtech.chebTcoeffs2chebUcoeffs(cT)
    cU_exact = ml.ml_add(ml.diag(ml.ml_mtimes(0.5, ml.ones(5, 1))), ml.diag(ml.ml_mtimes(ml.ml_neg(0.5), ml.ones(3, 1)), 2))
    cU_exact = ml.ml_set(cU_exact, 1, 1, 1)
    err = ml.norm(ml.ml_sub(ml.ml_get(cU, ml.ML_COLON), ml.ml_get(cU_exact, ml.ML_COLON)), ml.Inf)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    return pass_

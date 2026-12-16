"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/sampleTest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sampleTest(op: Any = _UNSET, values: Any = _UNSET, f: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = ml.sqrt(ml.max(ml.eps, ml.ml_getfield(pref, 'chebfuneps')))
    vscaleF = ml.max(ml.abs(values), ml.ml_empty(), 1)
    tol = ml.ml_times(tol, ml.max(ml.ml_mtimes(ml.ml_getfield(data, 'hscale'), vscaleF), ml.ml_getfield(data, 'vscale')))
    xeval = ml.ml_vertcat(ml.ml_neg(0.357998918959666), 0.036785641195074)
    vFun = ml.feval(f, xeval)
    vOp = ml.feval(op, xeval)
    err = ml.abs(ml.ml_sub(vOp, vFun))
    if ml.ml_bool(ml.all(ml.ml_le(ml.max(ml.abs(err)), tol))):
        pass_ = ml.true
    else:
        pass_ = ml.false
    return pass_

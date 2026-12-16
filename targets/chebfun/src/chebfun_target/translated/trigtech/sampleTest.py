"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/sampleTest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sampleTest(op: Any = _UNSET, f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    n = ml.length(f)
    tol = ml.sqrt(ml.max(ml.ml_getfield(pref, 'chebfuneps'), ml.eps))
    tol = ml.ml_times(tol, ml.max(ml.ml_dispatch('vscale', f)))
    xeval = ml.ml_vertcat(ml.ml_neg(0.357998918959666), 0.036785641195074)
    vFun = ml.feval(f, xeval)
    vOp = ml.feval(op, xeval)
    err = ml.abs(ml.ml_sub(vOp, vFun))
    if ml.ml_bool(ml.all(ml.ml_le(ml.max(err), tol))):
        pass_ = ml.true
    else:
        pass_ = ml.false
    return pass_

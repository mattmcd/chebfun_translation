"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigcoeffs(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        N = ml.length(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(N)) or ml.ml_bool(ml.ml_le(N, 0)))):
        out = ml.ml_empty()
        return out
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    numCols = _out_1
    out = ml.zeros(N, numCols)
    if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
        modes = ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(N, 1)), 2), ml.ml_mrdivide(ml.ml_sub(N, 1), 2))
    else:
        modes = ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(N), 2), ml.ml_sub(ml.ml_mrdivide(N, 2), 1))
    coeffsIndex = 1
    for k in ml.ml_iter(modes):
        F = f.make((lambda k=k: (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), k), x))))())
        out = ml.ml_set_cow(out, ml.ml_mtimes(0.5, ml.sum(ml.ml_times(F, f))), coeffsIndex, ml.ML_COLON)
        coeffsIndex = ml.ml_add(coeffsIndex, 1)
    return out

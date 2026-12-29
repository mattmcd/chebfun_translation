"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/trigBaryWeights.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigBaryWeights(x: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    V = ml.ml_empty()
    v = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, x)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_gt(m, 1)):
        if ml.ml_bool(ml.ml_gt(n, 1)):
            ml.error('CHEBFUN:trigBaryWts:matrix', 'Input must be a vector.')
        else:
            n = m
            x = ml.ml_transpose(x)
    if ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.diff(x), ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), n))), ml.ml_mtimes(ml.max(ml.abs(x)), ml.eps)))):
        w = ml.ones(ml.size(x))
        w = ml.ml_set_cow(w, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))
        return w
    if ml.ml_bool(ml.ml_lt(n, 2001)):
        V = ml.sin(ml.ml_mtimes(ml.ml_mrdivide(1, 2), ml.bsxfun(ml.ml_sub, x, ml.ml_transpose(x))))
        V = ml.ml_set_cow(V, 1, ml.ml_colon(1, ml.ml_end(V, 0, 1), ml.ml_add(n, 1)))
        VV = ml.exp(ml.sum(ml.log(ml.abs(V))))
        w = ml.ml_rdivide(1, ml.ml_transpose(ml.ml_times(ml.prod(ml.sign(V)), VV)))
    else:
        w = ml.ones(n, 1)
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            v = ml.sin(ml.ml_mtimes(ml.ml_mrdivide(1, 2), ml.ml_sub(ml.ml_get(x, j), x)))
            v = ml.ml_set_cow(v, 1, j)
            vv = ml.exp(ml.sum(ml.log(ml.abs(v))))
            w = ml.ml_set_cow(w, ml.ml_rdivide(1, ml.ml_mtimes(ml.prod(ml.sign(v)), vv)), j)
    w = ml.ml_rdivide(w, ml.norm(w, ml.inf))
    return w

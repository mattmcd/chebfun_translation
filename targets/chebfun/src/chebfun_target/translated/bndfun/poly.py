"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poly(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    onefunPoly = ml.ml_dispatch('poly', ml.ml_getfield(f, 'onefun'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, onefunPoly)
    m = _out_0
    n = _out_1
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(a, ml.ml_neg(1))) or ml.ml_bool(ml.ml_ne(b, 1)))):
        alpha = ml.ml_mrdivide(2, ml.ml_sub(b, a))
        beta = ml.ml_mrdivide(ml.ml_neg(ml.ml_add(b, a)), ml.ml_sub(b, a))
        out = ml.ml_get(onefunPoly, ml.ML_COLON, ml.ml_colon(ml.ml_end(onefunPoly, 1, 2), 1, ml.ml_neg(1)))
        for j in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(n, 1))):
            k = ml.ml_colon(j, ml.ml_sub(n, 1))
            binom = ml.round(ml.exp(ml.ml_sub(ml.ml_sub(ml.gammaln(ml.ml_add(k, 1)), ml.gammaln(ml.ml_add(ml.ml_sub(k, j), 1))), ml.gammaln(ml.ml_add(j, 1)))))
            bba = ml.repmat(ml.ml_times(ml.ml_times(binom, ml.ml_power(beta, ml.ml_sub(k, j))), ml.ml_mpower(alpha, j)), m, 1)
            out = ml.ml_set_cow(out, ml.sum(ml.ml_times(ml.ml_get(out, ml.ML_COLON, ml.ml_add(k, 1)), bba), 2), ml.ML_COLON, ml.ml_add(j, 1))
        out = ml.ml_get(out, ml.ML_COLON, ml.ml_colon(ml.ml_end(out, 1, 2), 1, ml.ml_neg(1)))
    else:
        out = onefunPoly
    return out

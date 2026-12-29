"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = cumsumContinuousDim(f)
    else:
        f = ml.ml_setfield(f, 'coeffs', ml.cumsum(ml.ml_getfield(f, 'coeffs'), 2))
    return f

def cumsumContinuousDim(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    b = ml.ml_empty()
    v = ml.ml_empty()
    c = ml.ml_getfield(f, 'coeffs')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    n = _out_0
    m = _out_1
    c = ml.ml_vertcat(c, ml.zeros(2, m))
    b = ml.zeros(ml.ml_add(n, 1), m)
    b = ml.ml_set_cow(b, ml.ml_rdivide(ml.ml_sub(ml.ml_get(c, ml.ml_colon(2, n), ml.ML_COLON), ml.ml_get(c, ml.ml_colon(4, ml.ml_add(n, 2)), ml.ML_COLON)), ml.repmat(ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(2, n))), 1, m)), ml.ml_colon(3, ml.ml_add(n, 1)), ml.ML_COLON)
    b = ml.ml_set_cow(b, ml.ml_sub(ml.ml_get(c, 1, ml.ML_COLON), ml.ml_mrdivide(ml.ml_get(c, 3, ml.ML_COLON), 2)), 2, ml.ML_COLON)
    v = ml.ones(1, n)
    v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    b = ml.ml_set_cow(b, ml.ml_mtimes(v, ml.ml_get(b, ml.ml_colon(2, ml.ml_end(b, 0, 2)), ml.ML_COLON)), 1, ml.ML_COLON)
    f = ml.ml_setfield(f, 'coeffs', b)
    f = ml.ml_dispatch('simplify', f)
    lval = ml.get(f, 'lval')
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1, ml.ML_COLON), lval), 1, ml.ML_COLON)
    f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    return f

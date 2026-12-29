"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/mean2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean2(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dims) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = ml.ml_empty()
        return g
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dims = ml.ml_horzcat(1, 2)
    dim1 = ml.ml_get(dims, 1)
    dim2 = ml.ml_get(dims, 2)
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 2)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        dom2 = ml.ml_array(ml.ml_get(dom, ml.ml_colon(1, 4)))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        dom2 = ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6)))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 2)))))):
        dom2 = ml.ml_array(ml.ml_get(dom, ml.ml_colon(3, 6)))
    else:
        ml.error('CHEBFUN:CHEBFUN3:mean2:dims', 'dims must be [1,2], [1,3], or [2,3].')
    g = ml.ml_mrdivide(ml.ml_dispatch('sum2', f, dims), ml.ml_mtimes(ml.diff(ml.ml_get(dom2, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom2, ml.ml_colon(3, 4)))))
    return g

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poly(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        try:
            f = ml.ml_dispatch('quasi2cheb', f)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            ml.error('CHEBFUN:CHEBFUN:poly:quasi', 'POLY does not support quasimatrices.')
    nfuns = ml.numel(ml.ml_getfield(f, 'funs'))
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        if ml.ml_bool(ml.ml_gt(nfuns, 1)):
            ml.warning('CHEBFUN:CHEBFUN:poly:multipleFuns', ml.ml_horzcat('F has more than one FUN.  Only the polynomial ', 'coefficients of the first FUN are returned.'))
        n = 1
    if ml.ml_bool(ml.ml_gt(n, nfuns)):
        ml.error('CHEBFUN:CHEBFUN:poly:nfuns', 'Chebfun only has %s FUNS', ml.num2str(nfuns))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(n))) or ml.ml_bool(ml.ml_lt(n, 0)))) or ml.ml_bool(ml.ml_ne(ml.round(n), n)))):
        ml.error('CHEBFUN:CHEBFUN:poly:input2', 'N should be a positive scalar integer.')
    out = ml.ml_dispatch('poly', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), n))
    return out

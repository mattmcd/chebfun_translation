"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, c: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, c, pref) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isa(c, 'double')):
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(c, 1), 1)) or ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(c), 1)) and ml.ml_bool(ml.ml_ne(ml.size(ml.ml_getfield(f, 'coeffs'), 2), ml.size(c, 2))))))):
            ml.error('CHEBFUN:CHEBTECH:rdivide:size', 'Matrix dimensions must agree.')
        if ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(c, ml.ML_COLON)))):
            f = f.make(ml.ml_nan(1, ml.size(f, 2)))
        elif ml.ml_bool(ml.ml_eq(ml.numel(c), 1)):
            f = ml.ml_setfield(f, 'coeffs', ml.ml_mrdivide(ml.ml_getfield(f, 'coeffs'), c))
        else:
            n = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
            f = ml.ml_setfield(f, 'coeffs', ml.ml_rdivide(ml.ml_getfield(f, 'coeffs'), ml.repmat(c, n, 1)))
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.NaN, ml.ML_COLON, ml.ml_eq(c, 0))
            f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    else:
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = chebtech.techPref()
        if ml.ml_bool(ml.isa(f, 'chebtech')):
            if ml.ml_bool(ml.isa(c, 'chebtech')):
                f = ml.compose(f, ml.ml_rdivide, c, ml.ml_empty(), pref)
            else:
                ml.error('CHEBFUN:CHEBTECH:rdivide:chebtechRdivideUnknown', 'rdivide does not know how to divide a CHEBTECH and a %s.', ml.class_(c))
        else:
            op = (lambda f=f: (lambda x: ml.ml_rdivide(f, x)))()
            f = ml.compose(c, op, ml.ml_empty(), ml.ml_empty(), pref)
    return f

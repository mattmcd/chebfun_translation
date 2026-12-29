"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/circshift.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def circshift(f: Any = _UNSET, a: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_gt(ml.numel(a), 1)):
        ml.error('CHEBFUN:TRIGTECH:circshift', 'Only scalar-valued shifts are allowed')
    if ml.ml_bool(ml.ml_eq(a, 0)):
        return f
    if ml.ml_bool(ml.mod(n, 2)):
        even_odd_fix = ml.ml_power(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), a)), ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(n, 1)), 2), ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
    else:
        even_odd_fix = ml.ml_power(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), a)), ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.ml_sub(ml.ml_mrdivide(n, 2), 1)))
    f = ml.ml_setfield(f, 'coeffs', ml.bsxfun(ml.ml_times, ml.ml_getfield(f, 'coeffs'), ml.ml_transpose(even_odd_fix)))
    f = ml.ml_setfield(f, 'values', f.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
    if ml.ml_bool(ml.ml_not(ml.isreal(a))):
        f = ml.ml_setfield(f, 'isReal', ml.ml_false(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    return f

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/round.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def round(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_not(ml.isfinite(f))):
        ml.error('CHEBFUN:CHEBFUN:round:inf', 'round() is not defined for functions which diverge to infinity.')
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        if ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, f))):
            f = ml.ml_mtimes(1j, ml.round(ml.imag(f)))
        else:
            f = ml.ml_add(ml.round(ml.real(f)), ml.ml_mtimes(1j, ml.round(ml.imag(f))))
        return f
    mmvals = ml.minandmax(f)
    minf = ml.min(ml.ml_get(mmvals, 1, ml.ML_COLON))
    maxf = ml.max(ml.ml_get(mmvals, 2, ml.ML_COLON))
    range = ml.floor(ml.ml_horzcat(minf, maxf))
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(ml.ml_get(range, 1), 1), ml.ml_add(ml.ml_get(range, 2), 1))):
        f = ml.ml_sub(ml.ml_add(ml.ml_dispatch('addBreaksAtRoots', ml.ml_add(ml.ml_sub(f, k), 0.5)), k), 0.5)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.round(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)), k)
        f = ml.ml_setfield(f, 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'pointValues', ml.round(ml.ml_getfield(f, 'pointValues')))
    f = ml.ml_dispatch('merge', f)
    return f

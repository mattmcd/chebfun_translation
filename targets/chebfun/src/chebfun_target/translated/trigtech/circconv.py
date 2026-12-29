"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/circconv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def circconv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = trigtech()
        return f
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)) or ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)))):
        ml.error('CHEBFUN:TRIGTECH:conv:array', 'No support for array-valued TRIGTECH objects.')
    nf = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
    ng = ml.size(ml.ml_getfield(g, 'coeffs'), 1)
    if ml.ml_bool(ml.ml_gt(nf, ng)):
        g = ml.ml_dispatch('prolong', g, nf)
    elif ml.ml_bool(ml.ml_lt(nf, ng)):
        f = ml.ml_dispatch('prolong', f, ng)
    n = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
    g = ml.circshift(g, ml.ml_neg(1))
    f = ml.ml_setfield(f, 'values', ml.ml_mtimes(ml.ml_mrdivide(2, n), ml.ifft(ml.ml_times(ml.fft(ml.ml_getfield(f, 'values')), ml.fft(ml.ml_getfield(g, 'values'))))))
    f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
    f = ml.ml_dispatch('simplify', f)
    f = ml.ml_setfield(f, 'ishappy', (ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_getfield(g, 'ishappy'))))
    f = ml.ml_setfield(f, 'isReal', (ml.ml_bool(ml.ml_getfield(f, 'isReal')) and ml.ml_bool(ml.ml_getfield(g, 'isReal'))))
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    if ml.ml_bool(ml.ml_getfield(f, 'ishappy')):
        f = ml.ml_dispatch('simplify', f)
    return f

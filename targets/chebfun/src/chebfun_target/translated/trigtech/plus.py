"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    data = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
    elif ml.ml_bool(ml.isa(g, 'double')):
        f = ml.ml_setfield(f, 'values', ml.bsxfun(ml.ml_add, ml.ml_getfield(f, 'values'), g))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(f, 'coeffs'), 2), 1)))):
            f = ml.ml_setfield(f, 'coeffs', ml.repmat(ml.ml_getfield(f, 'coeffs'), 1, ml.size(g, 2)))
        N = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            const_index = ml.ml_mrdivide(ml.ml_add(N, 1), 2)
        else:
            const_index = ml.ml_add(ml.ml_mrdivide(N, 2), 1)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_add(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), const_index, ml.ML_COLON), g), const_index, ml.ML_COLON)
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
        f = ml.ml_setfield(f, 'isReal', ml.ml_and(ml.ml_getfield(f, 'isReal'), ml.isreal(g)))
    elif ml.ml_bool(ml.isa(f, 'double')):
        f = ml.ml_add(g, f)
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'trigtech')) and ml.ml_bool(ml.isa(g, 'trigtech')))):
        nf = ml.size(ml.ml_getfield(f, 'values'), 1)
        ng = ml.size(ml.ml_getfield(g, 'values'), 1)
        if ml.ml_bool(ml.ml_gt(nf, ng)):
            g = ml.ml_dispatch('prolong', g, nf)
        elif ml.ml_bool(ml.ml_lt(nf, ng)):
            f = ml.ml_dispatch('prolong', f, ng)
        f = ml.ml_setfield(f, 'values', ml.ml_add(ml.ml_getfield(f, 'values'), ml.ml_getfield(g, 'values')))
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'isReal', ml.ml_and(ml.ml_getfield(f, 'isReal'), ml.ml_getfield(g, 'isReal')))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
        f = ml.ml_setfield(f, 'values', _nested_tmp)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON)))))):
            ishappy = (ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_getfield(g, 'ishappy')))
            z = ml.zeros(1, ml.size(ml.ml_getfield(f, 'values'), 2))
            data = ml.ml_setfield(data, 'vscale', z)
            f = f.make(z, data)
            f = ml.ml_setfield(f, 'ishappy', ishappy)
        else:
            f = ml.ml_setfield(f, 'ishappy', (ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_getfield(g, 'ishappy'))))
    else:
        ml.error('CHEBFUN:TRIGTECH:plus:typeMismatch', ml.ml_horzcat('Incompatible operation between objects.\\n', 'Make sure functions are of the same type.'))
    return f

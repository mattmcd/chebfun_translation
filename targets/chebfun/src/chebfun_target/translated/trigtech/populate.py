"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/populate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def populate(f: Any = _UNSET, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if data is not _UNSET:
        data = ml.ml_copy(data)
    valuesTemp = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op)))):
        if ml.ml_bool(ml.isnumeric(op)):
            f = ml.ml_setfield(f, 'values', op)
            f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(op))
        else:
            f = ml.ml_setfield(f, 'coeffs', ml.ml_cell_get(op, 2))
            f = ml.ml_setfield(f, 'values', f.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
        f = ml.ml_setfield(f, 'ishappy', ml.true)
        vscl = ml.max(ml.ml_getfield(data, 'vscale'), ml.ml_dispatch('vscale', f))
        f = ml.ml_setfield(f, 'isReal', ml.ml_le(ml.max(ml.abs(ml.imag(ml.ml_getfield(f, 'values')))), ml.ml_mtimes(3, ml.ml_mtimes(ml.eps, vscl))))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
        f = ml.ml_setfield(f, 'values', _nested_tmp)
        return f
    f = ml.ml_setfield(f, 'values', ml.ml_empty())
    pseudoRand = 0.376989633393435
    rndVal = ml.feval(op, ml.ml_sub(ml.ml_mtimes(2, pseudoRand), 1))
    if ml.ml_bool((ml.ml_bool(ml.any(ml.isnan(rndVal))) or ml.ml_bool(ml.any(ml.isinf(rndVal))))):
        ml.error('CHEBFUN:TRIGTECH:populate:isNan', 'Cannot handle functions that evaluate to Inf or NaN.')
    f = ml.ml_setfield(f, 'isReal', ml.ml_false(ml.size(rndVal)))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(rndVal))):
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'isReal'), ml.isreal(ml.ml_get(rndVal, k)), k)
        f = ml.ml_setfield(f, 'isReal', _nested_tmp)
    while ml.ml_bool(1):
        _out_0, _out_1 = ml.ml_call_nargout(2, f.refine, op, ml.ml_getfield(f, 'values'), pref)
        f = ml.ml_setfield(f, 'values', _out_0)
        giveUp = _out_1
        if ml.ml_bool(giveUp):
            break
        valuesTemp = ml.ml_getfield(f, 'values')
        valuesTemp = ml.ml_set_cow(valuesTemp, 0, ml.ml_not(ml.isfinite(ml.ml_getfield(f, 'values'))))
        data = ml.ml_setfield(data, 'vscale', ml.max(ml.ml_getfield(data, 'vscale'), ml.max(ml.abs(valuesTemp))))
        coeffs = f.vals2coeffs(ml.ml_getfield(f, 'values'))
        f = ml.ml_setfield(f, 'coeffs', coeffs)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', f, op, ml.ml_getfield(f, 'values'), data, pref)
        ishappy = _out_0
        cutoff = _out_1
        if ml.ml_bool(ishappy):
            f = ml.ml_dispatch('prolong', f, cutoff)
            break
    f = ml.ml_setfield(f, 'ishappy', ishappy)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    if ml.ml_bool(ishappy):
        return f
    return f

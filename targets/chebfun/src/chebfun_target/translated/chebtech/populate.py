"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/populate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def populate(f: Any = _UNSET, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if data is not _UNSET:
            data = ml.ml_copy(data)
        values = ml.ml_empty()
        valuesTemp = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op)))):
            values = op
            if ml.ml_bool(ml.isnumeric(op)):
                if ml.ml_bool(ml.all(ml.isnan(op))):
                    values = op
                else:
                    values = ml.ml_dispatch('extrapolate', f, values)
                f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(values))
            else:
                f = ml.ml_setfield(f, 'coeffs', ml.ml_cell_get(op, 2))
            f = ml.ml_setfield(f, 'ishappy', ml.true)
            return ml.ml_return_n(_nargout, f, values)
        values = ml.ml_empty()
        while ml.ml_bool(1):
            _out_0, _out_1 = ml.ml_call_nargout(2, f.refine, op, values, pref)
            values = _out_0
            giveUp = _out_1
            if ml.ml_bool(giveUp):
                break
            valuesTemp = values
            valuesTemp = ml.ml_set_cow(valuesTemp, 0, ml.ml_not(ml.isfinite(values)))
            data = ml.ml_setfield(data, 'vscale', ml.max(ml.ml_getfield(data, 'vscale'), ml.max(ml.abs(valuesTemp))))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extrapolate', f, values)
            values = _out_0
            maskNaN = _out_1
            maskInf = _out_2
            coeffs = f.vals2coeffs(values)
            f = ml.ml_setfield(f, 'coeffs', coeffs)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', f, op, values, data, pref)
            ishappy = _out_0
            cutoff = _out_1
            if ml.ml_bool(ishappy):
                f = ml.ml_dispatch('prolong', f, cutoff)
                break
            values = ml.ml_set_cow(values, ml.NaN, maskNaN, ml.ML_COLON)
            values = ml.ml_set_cow(values, ml.Inf, maskInf, ml.ML_COLON)
        f = ml.ml_setfield(f, 'ishappy', ishappy)
        if ml.ml_bool(ishappy):
            return ml.ml_return_n(_nargout, f, values)
        return ml.ml_return_n(_nargout, f, values)

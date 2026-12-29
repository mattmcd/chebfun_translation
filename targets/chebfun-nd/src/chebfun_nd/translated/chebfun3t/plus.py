"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    fCoeffsNew = ml.ml_empty()
    gCoeffsNew = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
    elif ml.ml_bool(ml.isa(g, 'double')):
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_add(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1, 1, 1), g), 1, 1, 1)
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
        f = ml.ml_setfield(f, 'vscale', ml.abs(ml.ml_add(ml.ml_getfield(f, 'vscale'), g)))
    elif ml.ml_bool(ml.isa(f, 'double')):
        f = ml.ml_add(g, f)
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun3t')) and ml.ml_bool(ml.isa(g, 'chebfun3t')))):
        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))):
            fCoeffs = ml.ml_getfield(f, 'coeffs')
            gCoeffs = ml.ml_getfield(g, 'coeffs')
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, fCoeffs)
            nxF = _out_0
            nyF = _out_1
            nzF = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, gCoeffs)
            nxG = _out_0
            nyG = _out_1
            nzG = _out_2
            fCoeffsNew = ml.zeros(ml.max(nxF, nxG), ml.max(nyF, nyG), ml.max(nzF, nzG))
            gCoeffsNew = ml.zeros(ml.max(nxF, nxG), ml.max(nyF, nyG), ml.max(nzF, nzG))
            fCoeffsNew = ml.ml_set_cow(fCoeffsNew, fCoeffs, ml.ml_colon(1, nxF), ml.ml_colon(1, nyF), ml.ml_colon(1, nzF))
            gCoeffsNew = ml.ml_set_cow(gCoeffsNew, gCoeffs, ml.ml_colon(1, nxG), ml.ml_colon(1, nyG), ml.ml_colon(1, nzG))
            f = ml.ml_setfield(f, 'coeffs', ml.ml_add(fCoeffsNew, gCoeffsNew))
            f = ml.ml_setfield(f, 'vscale', ml.ml_dispatch('vertscale', f))
        else:
            ml.error('CHEBFUN3T:plus: Inputs are not defined on the same domain.')
    return f

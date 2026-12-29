"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
        return f
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebtech'))):
        f = ml.ml_times(g, f, *(varargin[0] if varargin else ()))
        return f
    elif ml.ml_bool(ml.isa(g, 'double')):
        if ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)):
            f = ml.ml_setfield(f, 'coeffs', ml.bsxfun(ml.ml_times, ml.ml_getfield(f, 'coeffs'), g))
        else:
            f = ml.ml_setfield(f, 'coeffs', ml.ml_mtimes(ml.ml_getfield(f, 'coeffs'), g))
        if ml.ml_bool(ml.ml_not(ml.any(ml.ml_getfield(f, 'coeffs')))):
            f = ml.ml_setfield(f, 'coeffs', ml.ml_mtimes(0, ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1, ml.ML_COLON)))
        return f
    elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'chebtech'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'chebtech'))))):
        ml.error('CHEBFUN:CHEBTECH:times:typeMismatch', ml.ml_horzcat('Incompatible operation between objects.\\n', 'Make sure functions are of the same type.'))
    elif ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(f, 'coeffs'), 1), 1)):
        f = ml.ml_times(g, ml.ml_getfield(f, 'coeffs'))
        return f
    elif ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(g, 'coeffs'), 1), 1)):
        f = ml.ml_times(f, ml.ml_getfield(g, 'coeffs'))
        return f
    _out_0, _out_1 = ml.ml_call_nargout(2, coeff_times_main, ml.ml_getfield(f, 'coeffs'), ml.ml_getfield(g, 'coeffs'))
    f = ml.ml_setfield(f, 'coeffs', _out_0)
    pos = _out_1
    f = ml.ml_setfield(f, 'ishappy', (ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_getfield(g, 'ishappy'))))
    f = ml.ml_dispatch('simplify', f)
    if ml.ml_bool(pos):
        values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        values = ml.abs(values)
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(values))
    return f

def coeff_times_main(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        coeffs = ml.ml_empty()
        pos = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
        fn = _out_0
        fm = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, g)
        gn = _out_0
        gm = _out_1
        f = ml.ml_set_cow(f, 0, ml.ml_colon(ml.ml_add(fn, 1), ml.ml_sub(ml.ml_add(fn, gn), 1)), ml.ML_COLON)
        g = ml.ml_set_cow(g, 0, ml.ml_colon(ml.ml_add(gn, 1), ml.ml_sub(ml.ml_add(fn, gn), 1)), ml.ML_COLON)
        if ml.ml_bool(ml.ml_ne(fm, gm)):
            if ml.ml_bool(ml.ml_eq(fm, 1)):
                f = ml.repmat(f, 1, gm)
            elif ml.ml_bool(ml.ml_eq(gm, 1)):
                g = ml.repmat(g, 1, fm)
            else:
                ml.error('CHEBFUN:CHEBTECH:times:dim2', 'Inner matrix dimensions must agree.')
        pos = ml.false
        if ml.ml_bool(ml.all(ml.ml_eq(f, g))):
            coeffs = coeff_times(f, g)
            if ml.ml_bool(ml.isreal(f)):
                pos = ml.true
        elif ml.ml_bool(ml.all(ml.ml_eq(ml.conj(f), g))):
            coeffs = coeff_times(ml.conj(f), g)
            pos = ml.true
        else:
            coeffs = coeff_times(f, g)
        return ml.ml_return_n(_nargout, coeffs, pos)

def coeff_times(fc: Any = _UNSET, gc: Any = _UNSET) -> Any:
    hc = ml.ml_empty()
    mn = ml.size(fc, 1)
    t = ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(fc, 1, ml.ML_COLON)), ml.ml_get(fc, ml.ml_colon(2, ml.ml_end(fc, 0, 2)), ml.ML_COLON))
    x = ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(gc, 1, ml.ML_COLON)), ml.ml_get(gc, ml.ml_colon(2, ml.ml_end(gc, 0, 2)), ml.ML_COLON))
    xprime = ml.fft(ml.ml_vertcat(x, ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON)))
    aprime = ml.fft(ml.ml_vertcat(t, ml.ml_get(t, ml.ml_colon(ml.ml_end(t, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON)))
    Tfg = ml.ifft(ml.ml_times(aprime, xprime))
    hc = ml.ml_mtimes(0.25, ml.ml_vertcat(ml.ml_get(Tfg, 1, ml.ML_COLON), ml.ml_add(ml.ml_get(Tfg, ml.ml_colon(2, ml.ml_end(Tfg, 0, 2)), ml.ML_COLON), ml.ml_get(Tfg, ml.ml_colon(ml.ml_end(Tfg, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON))))
    hc = ml.ml_get(hc, ml.ml_colon(1, mn), ml.ML_COLON)
    return hc

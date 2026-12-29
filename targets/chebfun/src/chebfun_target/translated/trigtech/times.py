"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    fNew = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
        return f
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'trigtech'))):
        f = ml.ml_times(g, f, *(varargin[0] if varargin else ()))
        return f
    elif ml.ml_bool(ml.isa(g, 'double')):
        if ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)):
            f = ml.ml_setfield(f, 'values', ml.bsxfun(ml.ml_times, ml.ml_getfield(f, 'values'), g))
            f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
        else:
            f = ml.ml_setfield(f, 'values', ml.ml_mtimes(ml.ml_getfield(f, 'values'), g))
            f = ml.ml_setfield(f, 'coeffs', ml.ml_mtimes(ml.ml_getfield(f, 'coeffs'), g))
        f = ml.ml_setfield(f, 'isReal', ml.ml_and(ml.ml_getfield(f, 'isReal'), ml.isreal(g)))
        return f
    elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'trigtech'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'trigtech'))))):
        ml.error('CHEBFUN:TRIGTECH:times:typeMismatch', ml.ml_horzcat('Incompatible operation between objects.\\n', 'Make sure functions are of the same type.'))
    elif ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(f, 'values'), 1), 1)):
        f = ml.ml_times(g, ml.ml_getfield(f, 'values'))
        return f
    elif ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(g, 'values'), 1), 1)):
        f = ml.ml_times(f, ml.ml_getfield(g, 'values'))
        return f
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(f, 'values'))
    fn = _out_0
    fm = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(g, 'values'))
    gn = _out_0
    gm = _out_1
    fNew = ml.ml_dispatch('prolong', f, ml.ml_sub(ml.ml_add(fn, gn), 1))
    if ml.ml_bool(ml.ml_ne(fm, gm)):
        if ml.ml_bool(ml.ml_eq(fm, 1)):
            fNew = ml.ml_setfield(fNew, 'values', ml.repmat(ml.ml_getfield(fNew, 'values'), 1, gm))
            fNew = ml.ml_setfield(fNew, 'coeffs', ml.repmat(ml.ml_getfield(fNew, 'coeffs'), 1, gm))
        elif ml.ml_bool(ml.ml_eq(gm, 1)):
            g = ml.ml_setfield(g, 'values', ml.repmat(ml.ml_getfield(g, 'values'), 1, fm))
            g = ml.ml_setfield(g, 'coeffs', ml.repmat(ml.ml_getfield(g, 'coeffs'), 1, fm))
        else:
            ml.error('CHEBFUN:TRIGTECH:times:dim2', 'Inner matrix dimensions must agree.')
    pos = ml.false
    if ml.ml_bool(ml.isequal(f, g)):
        values = ml.ml_power(ml.ml_getfield(fNew, 'values'), 2)
        if ml.ml_bool(ml.isreal(f)):
            pos = ml.true
    elif ml.ml_bool(ml.isequal(ml.conj(f), g)):
        values = ml.ml_times(ml.conj(ml.ml_getfield(fNew, 'values')), ml.ml_getfield(fNew, 'values'))
        pos = ml.true
    else:
        gNew = ml.ml_dispatch('prolong', g, ml.ml_sub(ml.ml_add(fn, gn), 1))
        values = ml.ml_times(ml.ml_getfield(fNew, 'values'), ml.ml_getfield(gNew, 'values'))
    f = ml.ml_setfield(f, 'values', values)
    f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(values))
    f = ml.ml_setfield(f, 'ishappy', (ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_getfield(g, 'ishappy'))))
    f = ml.ml_dispatch('simplify', f)
    if ml.ml_bool(pos):
        f = ml.ml_setfield(f, 'values', ml.abs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'isReal', ml.ml_true(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
    else:
        f = ml.ml_setfield(f, 'isReal', ml.ml_and(ml.ml_getfield(f, 'isReal'), ml.ml_getfield(g, 'isReal')))
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    return f

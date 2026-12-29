"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/horzcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def horzcat(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    empties = ml.cellfun(ml.isempty, varargin)
    if ml.ml_bool(ml.all(empties)):
        out = ml.ml_cell_get(varargin, 1)
        return out
    else:
        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), empties)
    if ml.ml_bool(ml.ml_not(ml.all(ml.cell2mat(ml.cellfun((lambda f: ml.isa(f, 'trigtech')), varargin, 'UniformOutput', ml.false))))):
        ml.error('CHEBFUN:TRIGTECH:horzcat:typeMismatch', 'Incompatible operation between objects. Make sure functions are of the same type.')
    n = ml.max(ml.cellfun(ml.length, varargin))
    F = ml.cellfun((lambda n=n: (lambda f: ml.ml_dispatch('prolong', f, n)))(), varargin, 'UniformOutput', ml.false)
    out = ml.ml_cell_get(varargin, 1)
    out = ml.ml_setfield(out, 'coeffs', ml.cell2mat(ml.cellfun((lambda f: ml.ml_getfield(f, 'coeffs')), F, 'UniformOutput', ml.false)))
    out = ml.ml_setfield(out, 'values', ml.cell2mat(ml.cellfun((lambda f: ml.ml_getfield(f, 'values')), F, 'UniformOutput', ml.false)))
    areReal = ml.cellfun((lambda f: ml.ml_getfield(f, 'isReal')), F, 'UniformOutput', ml.false)
    out = ml.ml_setfield(out, 'isReal', ml.cell2mat(areReal))
    return out

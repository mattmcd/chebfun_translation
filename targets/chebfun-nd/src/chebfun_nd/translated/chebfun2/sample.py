"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sample(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
        m = _out_0
        n = _out_1
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            m = ml.ml_cell_get(varargin, 1)
            n = m
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            n = ml.ml_cell_get(varargin, 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        Cvals = ml.ml_dispatch('sample', C, n)
        Rvals = ml.ml_dispatch('sample', R, m)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_mtimes(ml.ml_mtimes(Cvals, D), ml.ml_transpose(Rvals)),))
        else:
            varargout = ml.ml_cell((Cvals, D, Rvals))
        return ml.ml_unpack_varargout(varargout, _nargout)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/chebpolyval2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpolyval2(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
            m = _out_0
            n = _out_1
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            ml.error('CHEBFUN:CHEBFUN2:chebpolyval2:inputs', 'Dimension not specified.')
        else:
            m = ml.ml_cell_get(varargin, 1)
            n = ml.ml_cell_get(varargin, 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        cols = _out_0
        d = _out_1
        rows = _out_2
        tech = chebfunpref().tech()
        C = tech.coeffs2vals(ml.chebcoeffs(cols, n))
        R = tech.coeffs2vals(ml.chebcoeffs(rows, m))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_mtimes(ml.ml_mtimes(C, d), ml.ml_transpose(R)),))
        else:
            varargout = ml.ml_cell((C, d, R))
        return ml.ml_unpack_varargout(varargout, _nargout)

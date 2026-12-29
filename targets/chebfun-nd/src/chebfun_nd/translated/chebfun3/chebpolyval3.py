"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebpolyval3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpolyval3(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
            m = _out_0
            n = _out_1
            p = _out_2
        elif ml.ml_bool(ml.ml_ne(_nargin, 4)):
            ml.error('CHEBFUN:CHEBFUN3:chebpolyval3:inputs', 'Dimension not specified.')
        else:
            m = ml.ml_cell_get(varargin, 1)
            n = ml.ml_cell_get(varargin, 2)
            p = ml.ml_cell_get(varargin, 3)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
        core = _out_0
        cols = _out_1
        rows = _out_2
        tubes = _out_3
        tech = chebfunpref().tech()
        colVals = tech.coeffs2vals(ml.chebcoeffs(cols, m))
        rowVals = tech.coeffs2vals(ml.chebcoeffs(rows, n))
        tubeVals = tech.coeffs2vals(ml.chebcoeffs(tubes, p))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((chebfun3.txm(chebfun3.txm(chebfun3.txm(core, colVals, 1), rowVals, 2), tubeVals, 3),))
        else:
            varargout = ml.ml_cell((core, colVals, rowVals, tubeVals))
        return ml.ml_unpack_varargout(varargout, _nargout)

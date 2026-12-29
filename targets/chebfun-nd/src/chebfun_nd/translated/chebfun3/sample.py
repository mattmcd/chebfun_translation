"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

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
        if ml.ml_bool(ml.ml_eq(_nargin, 4)):
            m = ml.ml_cell_get(varargin, 1)
            n = ml.ml_cell_get(varargin, 2)
            p = ml.ml_cell_get(varargin, 3)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
            m = _out_0
            n = _out_1
            p = _out_2
            m = ml.max(m, 51)
            n = ml.max(n, 51)
            p = ml.max(p, 51)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
        fCore = _out_0
        fCols = _out_1
        fRows = _out_2
        fTubes = _out_3
        Cvals = ml.ml_dispatch('sample', fCols, m)
        Rvals = ml.ml_dispatch('sample', fRows, n)
        Tvals = ml.ml_dispatch('sample', fTubes, p)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, Cvals, 1), Rvals, 2), Tvals, 3),))
        else:
            varargout = ml.ml_cell((fCore, Cvals, Rvals, Tvals))
        return ml.ml_unpack_varargout(varargout, _nargout)

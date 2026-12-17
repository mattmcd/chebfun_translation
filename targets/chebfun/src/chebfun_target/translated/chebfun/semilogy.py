"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/semilogy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def semilogy(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        h = ml.ml_empty()
        yData = ml.ml_empty()
        _cell_idx = ml.ml_colon(1, 3)
        h = ml.ml_cell_set(h, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.plot, *(varargin[0] if varargin else ())), _cell_idx)
        isCheb = ml.cellfun((lambda v: ml.isa(v, 'chebfun')), varargin)
        tol = ml.max(ml.cellfun((lambda f: ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f)))), ml.ml_get(varargin, isCheb)))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(h))):
            yData = ml.get(ml.ml_cell_get(h, j), 'yData')
            if ml.ml_bool(ml.ml_not(ml.iscell(yData))):
                yData = ml.ml_cell((yData,))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(yData))):
                if ml.ml_bool(ml.ml_gt(ml.min(ml.ml_get(ml.ml_cell_get(yData, k), ml.ML_COLON)), ml.ml_neg(tol))):
                    yData = ml.ml_cell_set(yData, ml.abs(ml.ml_cell_get(yData, k)), k)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(h, j)))):
                ml.set(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData', ml.ml_cell_get(yData, k))
        ml.set(gca, 'YScale', 'log')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell((h,))
        return ml.ml_unpack_varargout(varargout, _nargout)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/matrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def matrix(A: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        discType = ml.ml_empty()
        numericargs = ml.cellfun(ml.isnumeric, varargin)
        for k in ml.ml_iter(ml.find(ml.ml_not(ml.ml_ctranspose(ml.ml_get(numericargs, ml.ML_COLON))))):
            prefs = ml.ml_cell_get(varargin, k)
            discType = ml.ml_getfield(prefs, 'discretization')
            varargin = ml.ml_set(varargin, ml.ml_empty(), k)
        if ml.ml_bool(ml.isempty(discType)):
            prefs = cheboppref()
            discType = ml.ml_getfield(prefs, 'discretization')
        if ml.ml_bool(ml.ischar(discType)):
            if ml.ml_bool(ml.strcmp(discType, 'values')):
                discType = chebcolloc2
            elif ml.ml_bool(ml.strcmp(discType, 'coeffs')):
                discType = ultraS
        d = ml.ml_get(discType, A, *(varargin[0] if varargin else ()))
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'matrix', d), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)

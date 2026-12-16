"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/remez.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
minimax = LazySymbol('chebfun_target.translated.minimax', 'minimax')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def remez(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        ml.warning('CHEBFUN:CHEBFUN:remez', ml.ml_horzcat(' This command is deprecated.', ' Use minimax instead.'))
        polyOutput = detectType(f, *(varargin[0] if varargin else ()))
        if ml.ml_bool(polyOutput):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, *(varargin[0] if varargin else ()))
            p = _out_0
            err = _out_1
            status = _out_2
            varargout = ml.ml_cell((p, err, status))
        else:
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimax, f, *(varargin[0] if varargin else ()))
            p = _out_0
            q = _out_1
            r = _out_2
            err = _out_3
            status = _out_4
            varargout = ml.ml_cell((p, q, r, err, status))
        return ml.ml_unpack_varargout(varargout, _nargout)

def detectType(_unused_0: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (_unused_0,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    polyOutput = ml.ml_empty()
    isSilent = 0
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
        if ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, k))) and ml.ml_bool(ml.strcmpi('silent', ml.ml_cell_get(varargin, k))))):
            isSilent = 1
    polyOutput = ml.true
    if ml.ml_bool(ml.mod(ml.ml_sub(_nargin, isSilent), 2)):
        polyOutput = ml.false
    return polyOutput

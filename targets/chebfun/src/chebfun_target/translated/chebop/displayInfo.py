"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfo.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfo(mode: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        _switch_val = mode
        if ml.ml_switch_match(_switch_val, 'exactInitial'):
            chebop.displayInfoExactInitial(*(varargin[0] if varargin else ()))
        elif ml.ml_switch_match(_switch_val, 'init'):
            _out_0, _out_1 = ml.ml_call_nargout(2, chebop.displayInfoInit, *(varargin[0] if varargin else ()))
            displayFig = _out_0
            displayTimer = _out_1
            varargout = ml.ml_cell_set(varargout, displayFig, 1)
            varargout = ml.ml_cell_set(varargout, displayTimer, 2)
        elif ml.ml_switch_match(_switch_val, 'iter'):
            varargout = ml.ml_cell_set(varargout, chebop.displayInfoIter(*(varargin[0] if varargin else ())), 1)
            varargout = ml.ml_cell_set(varargout, ml.false, 2)
        elif ml.ml_switch_match(_switch_val, 'final'):
            chebop.displayInfoFinal(*(varargin[0] if varargin else ()))
        elif ml.ml_switch_match(_switch_val, 'linear'):
            chebop.displayInfoLinear(*(varargin[0] if varargin else ()))
        return ml.ml_unpack_varargout(varargout, _nargout)

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/ode15s.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ode15s(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        ml.warning('CHEBFUN:DOMAIN:ode15s:deprecated', ml.ml_horzcat('Usage of ODE15S via the @DOMAIN class is deprecated and may be ', 'removed from future releases. Please use chebfun.ode15s(...) instead.'))
        varargin = domain.toDouble(*(varargin[0] if varargin else ()))
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), chebfun.ode15s, *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)

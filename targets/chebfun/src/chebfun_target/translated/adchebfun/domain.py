"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/domain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
_cls_domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domain(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_not(ml.isnumeric(ml.ml_getfield(f, 'func')))):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'domain', ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
        else:
            tmp = chebfun(0, ml.ml_getfield(f, 'domain'))
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'domain', tmp, *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)

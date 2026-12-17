"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/wronskian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def wronskian(N: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    w = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop, N)
    L = _out_0
    ignored = _out_1
    fail = _out_2
    if ml.ml_bool(fail):
        ml.error('CHEBFUN:CHEBOP:wronskian:nonlinear', 'WRONSKIAN() only support linear operators.')
    w = ml.ml_dispatch('wronskian', L, *(varargin[0] if varargin else ()))
    return w

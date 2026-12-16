"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legvals2chebvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
legcoeffs2chebvals = LazySymbol('chebfun_target.translated.legcoeffs2chebvals', 'legcoeffs2chebvals')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legvals2chebvals(legvals: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    chebvals = ml.ml_empty()
    legcoeffs = chebfun.idlt(legvals)
    chebvals = legcoeffs2chebvals(legcoeffs, *(varargin[0] if varargin else ()))
    return chebvals

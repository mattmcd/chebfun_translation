"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/quasimatrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quasimatrix(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    G = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.iscell(F)) and ml.ml_bool(ml.any(ml.cellfun((lambda f: ml.isa(f, 'chebfun')), F))))):
        G = chebfun.cell2quasi(F)
        return G
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'chebfun'))):
        F = chebfun(F, *(varargin[0] if varargin else ()))
    G = ml.ml_dispatch('cheb2quasi', F)
    return G

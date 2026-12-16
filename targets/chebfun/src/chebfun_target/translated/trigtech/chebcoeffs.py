"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs(f: Any = _UNSET, N: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N, kind) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(N)))):
        ml.error('CHEBFUN:TRIGTECH:chebcoeffs:input', 'F does not have a finite Chebyshev series. Please input N.')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(kind)))):
        kind = 1
    if ml.ml_bool(ml.ml_le(N, 0)):
        out = ml.ml_empty()
        return out
    out = ml.chebcoeffs(chebtech1((lambda f=f: (lambda x: f.feval(x)))()), N, kind)
    return out

"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs(f: Any = _UNSET, N: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N, kind) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(N)))):
        N = ml.length(f)
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(kind)))):
        kind = 1
    if ml.ml_bool(ml.ml_eq(kind, 1)):
        out = ml.ml_getfield(f, 'coeffs')
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, out)
            s1 = _out_0
            s2 = _out_1
            out = ml.ml_vertcat(out, ml.zeros(ml.ml_sub(N, s1), s2))
            out = ml.ml_get(out, ml.ml_colon(1, N), ml.ML_COLON)
    elif ml.ml_bool(ml.ml_eq(kind, 2)):
        out = chebtech.chebTcoeffs2chebUcoeffs(ml.chebcoeffs(f, ml.ml_add(N, 2), 1))
        out = ml.ml_get(out, ml.ml_colon(1, N), ml.ML_COLON)
    else:
        ml.error('CHEBFUN:CHEBTECH:chebcoeffs:badKind', "'kind' input must be 1 or 2.")
    return out

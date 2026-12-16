"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebcoeffs2chebvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs2chebvals(chebcoeffs: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (chebcoeffs, kind) if _a is not _UNSET])
    chebvals = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        kind = 2
    if ml.ml_bool(ml.ml_eq(kind, 1)):
        chebvals = chebtech1.coeffs2vals(chebcoeffs)
    elif ml.ml_bool(ml.ml_eq(kind, 2)):
        chebvals = chebtech2.coeffs2vals(chebcoeffs)
    else:
        ml.error('CHEBFUN:chebcoeffs2chebvals:kind', 'Invalid Chebyshev kind. Must be 1 or 2.')
    return chebvals

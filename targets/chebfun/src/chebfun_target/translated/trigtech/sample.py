"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sample(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, n) if _a is not _UNSET])
        values = ml.ml_empty()
        points = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            n = ml.length(f)
        if ml.ml_bool(ml.ml_eq(n, ml.length(f))):
            values = ml.ml_getfield(f, 'values')
        else:
            values = trigtech.coeffs2vals(trigtech.alias(ml.ml_getfield(f, 'coeffs'), n))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            points = trigtech.trigpts(n)
        return ml.ml_return_n(_nargout, values, points)

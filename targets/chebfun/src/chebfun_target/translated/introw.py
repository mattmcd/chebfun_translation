"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/introw.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def introw(n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, dom) if _a is not _UNSET])
    r = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebpts, n, dom)
    r = _out_1
    return r
